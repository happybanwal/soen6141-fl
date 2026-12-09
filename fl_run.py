#!/usr/bin/env python3
"""
Run the fault-localization techniques (SOEN 6141 templated project, Phases 2 and 3).

Techniques (all under the SAME budget: <= 2 LLM calls per bug, every prompt <= --cap tokens,
max_tokens fixed, temperature 0):

  baseline      Phase 2 vanilla: task + issue + repository file list. No code, no retrieval.
  search        [A context/retrieval] BM25 over file contents picks the 10 most related files;
                the model sees those paths plus the functions each one defines. 1 call.
  search_paths  ablation of `search`: the same 10 paths, without the function lists.
  read          [A/D hierarchical] call 1 = baseline; call 2 shows the functions of the 3 files
                the model picked and asks for a final answer. 2 calls.
  check         [B feedback] call 1 = baseline; call 2 shows the code of the functions it
                named (or says a function does not exist) and asks it to keep or revise. 2 calls.
  check_nocode  ablation of `check`: call 2 only asks it to re-check, without any code.
  examples      [E adaptation] 2 solved bugs from the same project, picked by BM25 similarity
                from the mined pool (never from the evaluation set, never newer than the bug),
                shown before the task. 1 call.

(Technique family C, cross-model voting, needs no calls; analyze.py computes it.)

Caching: every response is stored under results/llm_cache/<sha256>.json, keyed on
model + run + max_tokens + prompt (the same key as fl_baseline.py, so the October baseline
answers are reused, not re-requested). Re-running the command only makes missing calls.

Usage
  export GROQ_API_KEY=... CEREBRAS_API_KEY=... GEMINI_API_KEY=... OPENROUTER_API_KEY=...
  python3 fl_run.py --bench data/eval_new.jsonl --pool data/pool_all.jsonl \
      --models cerebras:llama-3.3-70b google:gemma-3-27b-it \
      --techniques baseline search search_paths read check check_nocode examples
  python3 fl_run.py --bench data/eval_old.jsonl --models groq:openai/gpt-oss-20b --techniques baseline
"""
import argparse
import csv
import hashlib
import json
import re
import sys
import time
from collections import defaultdict
from pathlib import Path

import llm
from fl_baseline import PROMPT_TEMPLATE, build_prompt, load_jsonl
from fl_baseline import parse_prediction as _parse_prediction


def parse_prediction(text):
    """Same parser as October, but first removes Gemma's <thought>...</thought> block
    (and an unclosed one), so braces inside the reasoning cannot break the JSON match."""
    text = re.sub(r"<thought>.*?(</thought>|$)", "", text or "", flags=re.S)
    return _parse_prediction(text)
from repo_code import BM25, RepoCode, function_index, function_source, resolve_func

JSON_RULES = """Return ONLY a JSON object, with no other text, in exactly this format:
{"files": ["path/one.py", "path/two.py"], "functions": ["path/one.py::ClassName.method_name", "path/two.py::function_name"]}

Rules:
- "files": up to 5 file paths, most suspicious first.
- "functions": up to 5 functions, most suspicious first, written as path::QualifiedName (use ClassName.method for methods)."""


def est_tokens(text):
    return int(len(text) / 3.5) + 1


def issue_text(inst, max_chars):
    body = inst["issue_body"]
    if len(body) > max_chars:
        body = body[:max_chars] + "\n[...truncated]"
    return f"### Issue: {inst['issue_title']}\n{body}"


# ------------------------------------------------------------------ prompts

def p_search(inst, ranked, funcs, max_chars, with_functions, cap):
    head = (f"You are a software engineer performing fault localization.\n\n"
            f"Below is a GitHub issue reported against the repository {inst['repo']}, followed by "
            f"the 10 files that a keyword search found most related to it"
            f"{', with the functions each file defines' if with_functions else ''}. "
            f"The bug may also be in another file.\n\nIdentify where the bug is. {JSON_RULES}\n\n"
            f"{issue_text(inst, max_chars)}\n\n### Most related files\n")
    parts = []
    for path in ranked:
        block = path
        if with_functions:
            # short signatures, top-level names first, so all 10 files fit under the cap
            rows = sorted(funcs.get(path, []), key=lambda r: r[0].count("."))[:15]
            names = [f"  - {n}{s if len(s) <= 50 else '(...)'}" for n, s, _, _, _ in rows]
            block += "\n" + "\n".join(names) if names else ""
        if est_tokens(head + "\n".join(parts + [block])) > cap:
            break
        parts.append(block)
    return head + "\n".join(parts) + "\n"


def p_read(inst, picked, funcs, max_chars, cap):
    head = (f"You are a software engineer performing fault localization in {inst['repo']}.\n\n"
            f"{issue_text(inst, max_chars)}\n\n"
            f"In a first step you named the files below as the most likely location of the bug. "
            f"Here are the functions each of them defines (signature and first docstring line). "
            f"Use them to give your final answer; you may still change the files.\n\n{JSON_RULES}\n\n")
    parts = []
    for path in picked:
        rows = funcs.get(path)
        if rows is None:
            block = f"### {path}\n  (this file does not exist in the repository)"
        else:
            lines = [f"  - {n}{s}" + (f"  # {d}" if d else "") for n, s, d, _, _ in rows][:60]
            block = f"### {path}\n" + ("\n".join(lines) if lines else "  (no functions)")
        if est_tokens(head + "\n\n".join(parts + [block])) > cap:
            break
        parts.append(block)
    return head + "\n\n".join(parts) + "\n"


def p_check(inst, first_answer, snippets, max_chars, cap, with_code):
    head = (f"You are a software engineer performing fault localization in {inst['repo']}.\n\n"
            f"{issue_text(inst, max_chars)}\n\n"
            f"Your first answer was:\n{json.dumps(first_answer)}\n\n")
    if with_code:
        head += ("Here is the current code of the functions you named. Check whether this code can "
                 "cause the reported behaviour. Keep your answer if it is right; otherwise revise it.\n\n")
        parts = []
        for name, code in snippets:
            block = f"### {name}\n" + (f"```python\n{code}\n```" if code else
                                       "(no such function exists at this location)")
            if est_tokens(head + "\n\n".join(parts + [block]) + JSON_RULES) > cap:
                break
            parts.append(block)
        body = "\n\n".join(parts) + "\n\n"
    else:
        head += "Double-check your answer. Keep it if it is right; otherwise revise it.\n\n"
        body = ""
    return head + body + JSON_RULES + "\n"


def p_examples(inst, exemplars, base_prompt, cap):
    intro = ("Here are solved examples of earlier bugs from the same repository, with the location "
             "of the developer's fix:\n\n")
    blocks = []
    for ex in exemplars:
        body = " ".join(ex["issue_body"].split())[:400]
        ans = {"files": ex["gt_files"], "functions": ex["gt_functions"][:5]}
        block = f"Example issue: {ex['issue_title']}\n{body}\nAnswer: {json.dumps(ans)}"
        if est_tokens(intro + "\n\n".join(blocks + [block]) + base_prompt) > cap:
            break
        blocks.append(block)
    if not blocks:
        return base_prompt
    return intro + "\n\n".join(blocks) + "\n\n---\n\n" + base_prompt


# ------------------------------------------------------------------ runner

class Runner:
    def __init__(self, args):
        self.args = args
        self.out = Path(args.out)
        self.cache = self.out / "llm_cache"
        self.cache.mkdir(parents=True, exist_ok=True)
        self.tree_cache = self.out / "trees"
        self.tree_cache.mkdir(parents=True, exist_ok=True)
        self.runs_f = open(self.out / "runs.jsonl", "a")
        new = not (self.out / "cost_log_v2.csv").exists()
        self.cost_f = open(self.out / "cost_log_v2.csv", "a", newline="")
        self.cost = csv.writer(self.cost_f)
        if new:
            self.cost.writerow(["timestamp", "instance_id", "model", "technique", "run", "step",
                                "cached", "attempts", "prompt_tokens", "completion_tokens",
                                "total_tokens", "est_prompt_tokens", "wall_clock_s", "error"])
        self.repos = {}
        self.exhausted = set()
        self.pool = load_jsonl(args.pool) if args.pool and Path(args.pool).exists() else []

    def repo(self, name):
        if name not in self.repos:
            self.repos[name] = RepoCode(name, root=self.args.repos_dir)
        return self.repos[name]

    def files(self, inst):
        """Same file list as fl_baseline.py (reads its cached GitHub trees when present)."""
        f = self.tree_cache / f"{inst['repo'].replace('/', '__')}__{inst['base_commit']}.json"
        if f.exists():
            return json.loads(f.read_text())
        paths = self.repo(inst["repo"]).source_files(inst["base_commit"])
        f.write_text(json.dumps(paths))
        return paths

    def call(self, spec, prompt, inst, technique, run, step):
        """One cached LLM call. Returns (llm.Result-like dict, cached)."""
        service, model = llm.split_spec(spec)
        key_model = model if service == "groq" else spec  # groq keys match fl_baseline.py
        key = hashlib.sha256(f"{key_model}\n{run}\n{self.args.max_tokens}\n{prompt}".encode()).hexdigest()
        cf = self.cache / f"{key}.json"
        est = est_tokens(prompt)
        if cf.exists():
            rec = json.loads(cf.read_text())
            res, cached = rec, True
        elif est > self.args.cap:
            res, cached = {"response": "", "usage": {}, "error": "over_cap", "attempts": 0, "wall": 0}, False
        elif spec in self.exhausted:
            return None, False
        else:
            r = llm.call(spec, prompt, max_tokens=self.args.max_tokens)
            res = {"model": spec, "run": run, "prompt_sha256": key, "response": r.text,
                   "usage": r.usage, "error": r.error, "attempts": r.attempts, "wall": round(r.wall, 2)}
            cached = False
            if r.error == "daily_quota":
                print(f"  !! {spec}: daily quota reached; skipping it for the rest of this run")
                self.exhausted.add(spec)
                return None, False
            if not (r.error or "").startswith(("api_error", "gave_up")):
                cf.write_text(json.dumps(res))      # never cache transient failures
        u = res.get("usage") or {}
        self.cost.writerow([time.strftime("%Y-%m-%dT%H:%M:%S"), inst["instance_id"], spec, technique,
                            run, step, cached, res.get("attempts", 0), u.get("prompt_tokens", 0),
                            u.get("completion_tokens", 0), u.get("total_tokens", 0), est,
                            0 if cached else res.get("wall", 0), res.get("error") or ""])
        self.cost_f.flush()
        return res, cached

    def record(self, inst, spec, technique, run, pred, error, calls, extra=None):
        row = {"instance_id": inst["instance_id"], "model": spec, "technique": technique,
               "run": run, "prediction": pred, "error": error, "calls": calls}
        if extra:
            row.update(extra)
        self.runs_f.write(json.dumps(row) + "\n")
        self.runs_f.flush()

    # -- techniques ----------------------------------------------------------------
    def baseline_answer(self, inst, spec, run, technique="baseline", step=1):
        prompt = build_prompt(inst, self.files(inst), self.args.max_body_chars)
        res, _ = self.call(spec, prompt, inst, technique, run, step)
        if res is None:
            return None, None
        pred = parse_prediction(res.get("response") or "")
        return res, pred

    def run_one(self, inst, spec, technique, run):
        A = self.args
        if technique == "baseline":
            res, pred = self.baseline_answer(inst, spec, run)
            if res is None:
                return
            self.record(inst, spec, technique, run, pred, res.get("error") if not pred else None, 1)
            return

        repo = self.repo(inst["repo"])
        sha = inst["base_commit"]

        if technique in ("search", "search_paths"):
            files = self.files(inst)
            docs = {p: p.replace("/", " ") + " " + repo.read(sha, p) for p in files}
            query = inst["issue_title"] + "\n" + inst["issue_body"][:A.max_body_chars]
            ranked = BM25(docs).rank(query, k=10) or files[:10]
            funcs = {p: function_index(repo.read(sha, p)) for p in ranked}
            prompt = p_search(inst, ranked, funcs, A.max_body_chars,
                              technique == "search", A.cap)
            res, _ = self.call(spec, prompt, inst, technique, run, 1)
            if res is None:
                return
            pred = parse_prediction(res.get("response") or "")
            gold = set(inst["gt_files"])
            self.record(inst, spec, technique, run, pred, res.get("error") if not pred else None, 1,
                        {"retrieval_hit_at_10": bool(gold & set(ranked))})
            return

        if technique == "search_read":
            # composition: step 1 is exactly the Search prompt (so it reuses Search's cached
            # answer), step 2 is exactly the Read follow-up over the files Search chose.
            files = self.files(inst)
            docs = {p: p.replace("/", " ") + " " + repo.read(sha, p) for p in files}
            query = inst["issue_title"] + "\n" + inst["issue_body"][:A.max_body_chars]
            ranked = BM25(docs).rank(query, k=10) or files[:10]
            funcs = {p: function_index(repo.read(sha, p)) for p in ranked}
            prompt1 = p_search(inst, ranked, funcs, A.max_body_chars, True, A.cap)
            res1, _ = self.call(spec, prompt1, inst, technique, run, 1)
            if res1 is None:
                return
            pred1 = parse_prediction(res1.get("response") or "")
            if not pred1:
                self.record(inst, spec, technique, run, None, res1.get("error") or "step1_invalid", 1)
                return
            known = set(files)
            picked = [p.strip() for p in pred1["files"]][:3]
            funcs2 = {p: function_index(repo.read(sha, p)) for p in picked if p in known}
            prompt2 = p_read(inst, picked, funcs2, A.max_body_chars, A.cap)
            res2, _ = self.call(spec, prompt2, inst, technique, run, 2)
            if res2 is None:
                return
            pred2 = parse_prediction(res2.get("response") or "")
            self.record(inst, spec, technique, run, pred2 or pred1, None, 2,
                        {"step2_valid": bool(pred2), "step1_prediction": pred1})
            return

        if technique in ("read", "check", "check_nocode"):
            res1, pred1 = self.baseline_answer(inst, spec, run, technique, 1)
            if res1 is None:
                return
            if not pred1:   # first step unusable: the technique has nothing to work with
                self.record(inst, spec, technique, run, None, res1.get("error") or "step1_invalid", 1)
                return
            if technique == "read":
                files = set(self.files(inst))
                picked = [p.strip() for p in pred1["files"]][:3]
                funcs = {p: function_index(repo.read(sha, p)) for p in picked if p in files}
                prompt = p_read(inst, picked, funcs, A.max_body_chars, A.cap)
            else:
                snippets = []
                known = self.files(inst)
                for fn in pred1["functions"][:3]:
                    path, _, qual = resolve_func(fn, known).partition("::")
                    code = function_source(repo.read(sha, path.strip()), qual.strip()) if qual else None
                    snippets.append((fn, code))
                prompt = p_check(inst, pred1, snippets, A.max_body_chars, A.cap,
                                 with_code=(technique == "check"))
            res2, _ = self.call(spec, prompt, inst, technique, run, 2)
            if res2 is None:
                return
            pred2 = parse_prediction(res2.get("response") or "")
            # If step 2 is unusable, fall back to the step-1 answer (and log that it happened).
            self.record(inst, spec, technique, run, pred2 or pred1, None, 2,
                        {"step2_valid": bool(pred2), "step1_prediction": pred1})
            return

        if technique == "examples":
            created = inst["issue_created_at"]
            eval_ids = self.eval_ids
            cands = [p for p in self.pool if p["repo"] == inst["repo"]
                     and p["instance_id"] not in eval_ids and p["issue_created_at"] < created]
            exemplars = []
            if cands:
                docs = {c["instance_id"]: c["issue_title"] + " " + c["issue_body"][:2000] for c in cands}
                by_id = {c["instance_id"]: c for c in cands}
                ranked = BM25(docs).rank(inst["issue_title"] + " " + inst["issue_body"][:2000], k=2)
                exemplars = [by_id[i] for i in ranked]
            base_prompt = build_prompt(inst, self.files(inst), A.max_body_chars)
            prompt = p_examples(inst, exemplars, base_prompt, A.cap)
            res, _ = self.call(spec, prompt, inst, technique, run, 1)
            if res is None:
                return
            pred = parse_prediction(res.get("response") or "")
            self.record(inst, spec, technique, run, pred, res.get("error") if not pred else None, 1,
                        {"n_examples": len(exemplars)})
            return

        raise SystemExit(f"unknown technique {technique}")

    def main(self):
        A = self.args
        insts = load_jsonl(A.bench)
        if A.limit:
            insts = insts[:A.limit]
        if A.shard:
            k, n = (int(x) for x in A.shard.split("/"))
            insts = [i for j, i in enumerate(sorted(insts, key=lambda i: i["instance_id"])) if j % n == k - 1]
        self.eval_ids = {i["instance_id"] for i in insts}
        for spec in ([] if A.prepare else A.models):
            if not llm.have_key(spec):
                sys.exit(f"Missing API key for {spec} (see llm.py for the variable names)")
        insts.sort(key=lambda i: (i["repo"], i["base_commit"]))
        if A.prepare:
            for inst in insts:
                n = len(self.files(inst))
                over = est_tokens(build_prompt(inst, self.files(inst), A.max_body_chars)) > A.cap
                print(f"  {inst['instance_id']:<42} {n:>5} source files"
                      f"{'   (baseline prompt over the cap: only Search can run)' if over else ''}")
            print("Prepared: projects cloned and file lists cached. Now start the runs.")
            return
        total = len(insts) * len(A.models) * len(A.techniques) * len(A.runs)
        done = 0
        for inst in insts:
            for spec in A.models:
                for technique in A.techniques:
                    for run in A.runs:
                        done += 1
                        t0 = time.time()
                        try:
                            self.run_one(inst, spec, technique, run)
                        except Exception as e:  # one broken instance must not stop the night run
                            print(f"  ERROR {inst['instance_id']} {technique}: {type(e).__name__}: {e}")
                            self.record(inst, spec, technique, run, None, f"harness:{type(e).__name__}", 0)
                        print(f"[{done}/{total}] {inst['instance_id']:<42} {spec:<32} "
                              f"{technique:<13} run{run} {time.time() - t0:5.1f}s", flush=True)
        if self.exhausted:
            print("\nDaily quota reached for:", ", ".join(sorted(self.exhausted)),
                  "\nRe-run the same command tomorrow (or later) to fill in the missing calls.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--bench", required=True)
    ap.add_argument("--pool", default="data/pool_all.jsonl",
                    help="all mined instances, used only to pick examples for the 'examples' technique")
    ap.add_argument("--models", nargs="+", default=[])
    ap.add_argument("--prepare", action="store_true",
                    help="clone projects and cache file lists only (run once before parallel runs)")
    ap.add_argument("--techniques", nargs="+", default=["baseline"])
    ap.add_argument("--runs", nargs="+", type=int, default=[1])
    ap.add_argument("--out", default="results")
    ap.add_argument("--repos-dir", default="repos")
    ap.add_argument("--cap", type=int, default=3500, help="max prompt tokens (estimated), same for all")
    ap.add_argument("--max-tokens", type=int, default=4096)
    ap.add_argument("--max-body-chars", type=int, default=6000)
    ap.add_argument("--limit", type=int, default=0, help="only the first N instances (for testing)")
    ap.add_argument("--shard", default="", help="k/n: run only every n-th bug starting at k, to use n terminals")
    Runner(ap.parse_args()).main()


if __name__ == "__main__":
    main()
