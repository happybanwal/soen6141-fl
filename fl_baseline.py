#!/usr/bin/env python3
"""
Vanilla baseline + evaluation for LLM fault localization (SOEN 6141 templated project).

VANILLA CONFIG (Phase 2): task description + ONE instance (issue text + list of
non-test .py files at the fix's base commit). No retrieval, no feedback, no code.
The model returns a ranked list of suspicious files and functions as JSON.

Subcommands
  run   query models, with response caching (keyed on prompt hash) and cost logging
  eval  score predictions: Top-1/3/5 and MRR at file + function level,
        output validity rate, per repo, and with/without "file named in issue" leaks

Usage
  export GITHUB_TOKEN=ghp_xxx          # to fetch repo file trees
  export GROQ_API_KEY=gsk_xxx          # https://console.groq.com/keys
  python fl_baseline.py run  --benchmark data/benchmark_sample.jsonl
  python fl_baseline.py eval --benchmark data/benchmark_sample.jsonl
  (default models: openai/gpt-oss-20b and qwen/qwen3.8-27b on Groq)
"""
import argparse
import csv
import hashlib
import json
import os
import re
import sys
import time
from collections import defaultdict
from pathlib import Path

import requests

GITHUB_API = "https://api.github.com"
LLM_URL = os.environ.get("LLM_BASE_URL", "https://api.groq.com/openai/v1") + "/chat/completions"
# Same "not source code" rule as mine_benchmark.py: tests, docs, examples, build/config scripts.
TEST_PATH_RE = re.compile(
    r"(^|/)(tests?|testing|docs?|examples?|benchmarks?|scripts?)(/|$)"
    r"|(^|/)test_[^/]*\.py$|_test\.py$|(^|/)(conftest|setup|noxfile|conf)\.py$")
KS = (1, 3, 5)

PROMPT_TEMPLATE = """You are a software engineer performing fault localization.

Below is a GitHub issue reported against the repository {repo}, followed by the list of Python source files in the repository at the commit where the bug exists.

Identify where the bug is. Return ONLY a JSON object, with no other text, in exactly this format:
{{"files": ["path/one.py", "path/two.py"], "functions": ["path/one.py::ClassName.method_name", "path/two.py::function_name"]}}

Rules:
- "files": up to 5 file paths from the list below, most suspicious first.
- "functions": up to 5 functions, most suspicious first, written as path::QualifiedName (use ClassName.method for methods).

### Issue: {title}
{body}

### Repository Python files
{files}
"""


# ---------------------------------------------------------------- helpers

def load_jsonl(path):
    with open(path) as f:
        return [json.loads(line) for line in f if line.strip()]


def github_tree(repo, sha, cache_dir):
    """Non-test .py file paths at a commit (cached on disk for reproducibility)."""
    cache = cache_dir / f"{repo.replace('/', '__')}__{sha}.json"
    if cache.exists():
        return json.loads(cache.read_text())
    headers = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    r = requests.get(f"{GITHUB_API}/repos/{repo}/git/trees/{sha}",
                     params={"recursive": "1"}, headers=headers, timeout=60)
    r.raise_for_status()
    data = r.json()
    if data.get("truncated"):
        print(f"  warning: tree for {repo}@{sha[:7]} is truncated", file=sys.stderr)
    paths = sorted(e["path"] for e in data["tree"]
                   if e["type"] == "blob" and e["path"].endswith(".py")
                   and not TEST_PATH_RE.search(e["path"]))
    cache.parent.mkdir(parents=True, exist_ok=True)
    cache.write_text(json.dumps(paths))
    return paths


def build_prompt(inst, files, max_body_chars):
    body = inst["issue_body"]
    if len(body) > max_body_chars:
        body = body[:max_body_chars] + "\n[...truncated]"
    return PROMPT_TEMPLATE.format(repo=inst["repo"], title=inst["issue_title"],
                                  body=body, files="\n".join(files))


def call_llm(model, prompt, max_tokens):
    """One chat completion at temperature 0. Returns (text, usage, attempts, error).
    A model-side generation failure (e.g. gpt-oss hallucinating a tool call) is returned
    as error='tool_use_failed' with the raw generation as text: it counts as an INVALID
    output, not a crash."""
    headers = {"Authorization": f"Bearer {os.environ['GROQ_API_KEY']}",
               "Content-Type": "application/json"}
    payload = {"model": model, "temperature": 0, "max_tokens": max_tokens,
               "messages": [{"role": "user", "content": prompt}]}
    for attempt in range(1, 9):
        r = requests.post(LLM_URL, headers=headers, json=payload, timeout=180)
        if r.status_code == 429 or r.status_code >= 500:
            wait = float(r.headers.get("retry-after", 2 ** min(attempt, 6)))
            print(f"    {r.status_code}, retrying in {wait:.0f}s", file=sys.stderr)
            time.sleep(wait + 1)
            continue
        if r.status_code == 400:
            try:
                err = r.json().get("error", {})
            except ValueError:
                err = {}
            if err.get("code") in ("tool_use_failed", "json_validate_failed"):
                return err.get("failed_generation", ""), {}, attempt, err["code"]
        if r.status_code != 200:
            raise RuntimeError(f"LLM API error {r.status_code} for model '{model}': {r.text[:500]}")
        data = r.json()
        choice = data["choices"][0]
        text = choice["message"].get("content") or ""
        error = "truncated" if choice.get("finish_reason") == "length" else None
        return text, data.get("usage", {}), attempt, error
    raise RuntimeError(f"LLM call failed after retries: {r.status_code} {r.text[:200]}")


def parse_prediction(text):
    """Extract {"files": [...], "functions": [...]} from model output. None if invalid."""
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)
    candidates = re.findall(r"\{.*\}", text, flags=re.S)
    for cand in candidates:
        try:
            obj = json.loads(cand)
        except json.JSONDecodeError:
            continue
        if isinstance(obj, dict) and isinstance(obj.get("files"), list):
            files = [f for f in obj["files"] if isinstance(f, str)][:5]
            funcs = [f for f in obj.get("functions", []) if isinstance(f, str)][:5]
            if files:
                return {"files": files, "functions": funcs}
    return None


def norm_func(s):
    """Compare functions as file::Qualified.name; tolerate '.py:' or spaces."""
    s = s.strip().replace(" ", "")
    if "::" not in s and ".py:" in s:
        s = s.replace(".py:", ".py::", 1)
    return s


# ---------------------------------------------------------------- run

def cmd_run(args):
    if not os.environ.get("GROQ_API_KEY"):
        sys.exit("Set GROQ_API_KEY first (https://console.groq.com/keys).")
    instances = load_jsonl(args.benchmark)
    out = Path(args.out)
    cache_dir = out / "llm_cache"
    tree_dir = out / "trees"
    cache_dir.mkdir(parents=True, exist_ok=True)
    preds_path = out / "predictions.jsonl"
    cost_path = out / "cost_log.csv"
    new_cost_file = not cost_path.exists()

    with open(preds_path, "a") as fp, open(cost_path, "a", newline="") as fc:
        cost = csv.writer(fc)
        if new_cost_file:
            cost.writerow(["timestamp", "instance_id", "model", "run", "cached",
                           "attempts", "prompt_tokens", "completion_tokens",
                           "total_tokens", "wall_clock_s", "valid_output"])
        for model in args.models:
            for run in range(1, args.runs + 1):
                print(f"== {model}  run {run}/{args.runs}")
                for inst in instances:
                    files = github_tree(inst["repo"], inst["base_commit"], tree_dir)
                    prompt = build_prompt(inst, files, args.max_body_chars)
                    key = hashlib.sha256(
                        f"{model}\n{run}\n{args.max_tokens}\n{prompt}".encode()).hexdigest()
                    cache_file = cache_dir / f"{key}.json"
                    t0 = time.time()
                    if cache_file.exists():
                        rec = json.loads(cache_file.read_text())
                        cached, attempts, usage = True, 0, rec["usage"]
                    else:
                        text, usage, attempts, error = call_llm(model, prompt, args.max_tokens)
                        rec = {"model": model, "run": run, "prompt_sha256": key,
                               "response": text, "usage": usage, "error": error}
                        cache_file.write_text(json.dumps(rec))
                        cached = False
                    wall = round(time.time() - t0, 2)
                    pred = parse_prediction(rec["response"])
                    fp.write(json.dumps({"instance_id": inst["instance_id"], "model": model,
                                         "run": run, "prediction": pred,
                                         "prompt_sha256": key}) + "\n")
                    fp.flush()
                    cost.writerow([time.strftime("%Y-%m-%dT%H:%M:%S"), inst["instance_id"],
                                   model, run, cached, attempts,
                                   usage.get("prompt_tokens", 0),
                                   usage.get("completion_tokens", 0),
                                   usage.get("total_tokens", 0), wall, pred is not None])
                    fc.flush()
                    status = "cached" if cached else f"{wall}s"
                    note = f"  ({rec['error']})" if rec.get("error") else ""
                    print(f"  {inst['instance_id']:<40} {status:>8}  "
                          f"{'valid' if pred else 'INVALID'}{note}")


# ---------------------------------------------------------------- eval

def first_hit_rank(ranked, gold):
    for i, item in enumerate(ranked, 1):
        if item in gold:
            return i
    return None


def summarize(rows):
    n = len(rows)
    if n == 0:
        return {}
    res = {"n": n, "valid_rate": sum(r["valid"] for r in rows) / n}
    for level in ("file", "func"):
        # function-level metrics only over instances that HAVE function ground truth
        scored = [r for r in rows if level == "file" or r["has_func_gt"]]
        m = len(scored) or 1
        ranks = [r[f"{level}_rank"] for r in scored]
        for k in KS:
            res[f"{level}_top{k}"] = sum(1 for x in ranks if x and x <= k) / m
        res[f"{level}_mrr"] = sum(1 / x for x in ranks if x) / m
    res["n_func"] = sum(1 for r in rows if r["has_func_gt"])
    return res


def cmd_eval(args):
    instances = {i["instance_id"]: i for i in load_jsonl(args.benchmark)}
    preds = load_jsonl(Path(args.out) / "predictions.jsonl")
    # keep the latest prediction per (instance, model, run)
    latest = {}
    for p in preds:
        latest[(p["instance_id"], p["model"], p["run"])] = p

    rows = []
    for (iid, model, run), p in latest.items():
        inst = instances.get(iid)
        if inst is None:
            continue
        pred = p["prediction"] or {"files": [], "functions": []}
        gold_files = set(inst["gt_files"])
        gold_funcs = {norm_func(f) for f in inst["gt_functions"]}
        rows.append({
            "model": model, "run": run, "repo": inst["repo"],
            "leak": bool(inst.get("file_named_in_issue")),
            "valid": p["prediction"] is not None,
            "has_func_gt": bool(gold_funcs),
            "file_rank": first_hit_rank([f.strip() for f in pred["files"]], gold_files),
            "func_rank": (first_hit_rank([norm_func(f) for f in pred["functions"]], gold_funcs)
                          if gold_funcs else None),
        })

    groups = defaultdict(list)
    for r in rows:
        groups[(r["model"], "ALL")].append(r)
        groups[(r["model"], f"repo={r['repo']}")].append(r)
        groups[(r["model"], "leak=yes" if r["leak"] else "leak=no")].append(r)

    cols = ["n", "valid_rate"] + [f"file_top{k}" for k in KS] + ["file_mrr"] \
        + ["n_func"] + [f"func_top{k}" for k in KS] + ["func_mrr"]
    table = [["model", "subset"] + cols]
    for (model, subset), rs in sorted(groups.items()):
        s = summarize(rs)
        table.append([model, subset] +
                     [s[c] if c in ("n", "n_func") else f"{s[c]:.2f}" for c in cols])

    widths = [max(len(str(row[i])) for row in table) for i in range(len(table[0]))]
    for row in table:
        print("  ".join(str(v).ljust(w) for v, w in zip(row, widths)))

    out_csv = Path(args.out) / "results.csv"
    with open(out_csv, "w", newline="") as f:
        csv.writer(f).writerows(table)

    # cost summary
    cost_path = Path(args.out) / "cost_log.csv"
    if cost_path.exists():
        agg = defaultdict(lambda: {"calls": 0, "tokens": 0, "wall": 0.0})
        with open(cost_path) as f:
            for r in csv.DictReader(f):
                if r["cached"] == "True":
                    continue
                a = agg[r["model"]]
                a["calls"] += 1
                a["tokens"] += int(r["total_tokens"] or 0)
                a["wall"] += float(r["wall_clock_s"] or 0)
        print("\nCost (uncached calls):")
        for m, a in agg.items():
            print(f"  {m}: {a['calls']} calls, {a['tokens']:,} tokens, {a['wall']:.0f}s wall-clock")
    print(f"\nWrote {out_csv}")


def cmd_invalid(args):
    """List every invalid output with its failure type and the start of the raw response."""
    instances = {i["instance_id"] for i in load_jsonl(args.benchmark)}
    preds = load_jsonl(Path(args.out) / "predictions.jsonl")
    latest = {(p["instance_id"], p["model"], p["run"]): p for p in preds}
    cache_dir = Path(args.out) / "llm_cache"
    counts = defaultdict(lambda: defaultdict(int))
    for (iid, model, run), p in sorted(latest.items()):
        if iid not in instances or p["prediction"] is not None:
            continue
        rec = json.loads((cache_dir / f"{p['prompt_sha256']}.json").read_text())
        resp = rec.get("response") or ""
        kind = rec.get("error") or ("empty_response" if not resp.strip()
                                    else "no_valid_json")
        counts[model][kind] += 1
        snippet = " ".join(resp.split())[:160]
        print(f"[{model}] {iid}  -> {kind}\n    {snippet or '(empty)'}\n")
    print("Invalid outputs by cause:")
    for model, c in counts.items():
        print(f"  {model}: " + ", ".join(f"{k}={v}" for k, v in sorted(c.items())))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("run", "eval", "invalid"):
        p = sub.add_parser(name)
        p.add_argument("--benchmark", default="data/benchmark.jsonl")
        p.add_argument("--out", default="results")
        if name == "run":
            p.add_argument("--models", nargs="+",
                           default=["openai/gpt-oss-20b", "qwen/qwen3.8-27b"])
            p.add_argument("--runs", type=int, default=1,
                           help="temperature 0 is deterministic; use 3 to measure variance")
            p.add_argument("--max-tokens", type=int, default=4096,
                           help="room for reasoning models to think before the JSON answer")
            p.add_argument("--max-body-chars", type=int, default=6000)
    args = ap.parse_args()
    {"run": cmd_run, "eval": cmd_eval, "invalid": cmd_invalid}[args.cmd](args)


if __name__ == "__main__":
    main()
