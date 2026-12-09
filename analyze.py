#!/usr/bin/env python3
"""
All numbers, tables and figures for the final report.

Reads   data/eval_new.jsonl, data/eval_old.jsonl, results/runs.jsonl, results/cost_log_v2.csv,
        results/trees/ (project size), and (optionally) repos/ to check whether predicted
        functions exist.
Writes  results/analysis/summary.json   every number, machine-readable
        results/analysis/tables.md      every table, ready to paste
        results/analysis/fig_*.png      figures

Metrics (per model x technique):
  valid        model produced a usable answer
  file@k       a correct file is among the top k predicted files (k = 1, 3, 5)
  file_all@5   ALL files changed by the fix are in the top 5 (strict, multi-location bugs)
  file_mrr     mean reciprocal rank of the first correct file
  func@k       same at function level, over bugs whose fix is inside a function
  PRIMARY      func@1 on the "fair" subset (report does not name the buggy file)
Variance: 95% bootstrap confidence intervals (2,000 resamples, seed 0) and, where runs 1-3
exist, run-to-run agreement. Paired comparison vs baseline: wins / losses on the same bugs,
exact two-sided sign test (McNemar).
Technique C ("vote"): Borda-count over the baseline answers of all models (a non-LLM selector).
"""
import argparse
import csv
import json
import math
import random
from collections import Counter, defaultdict
from pathlib import Path

from fl_baseline import norm_func
from repo_code import resolve_func

KS = (1, 3, 5)
ORDER = ["baseline", "search", "search_paths", "read", "check", "check_nocode", "examples", "search_read", "vote"]
LABEL = {"baseline": "Baseline", "search": "Search (A)", "search_paths": "Search, paths only (abl.)",
         "read": "Read (A/D)", "check": "Check (B)", "check_nocode": "Check, no code (abl.)",
         "examples": "Examples (E)", "search_read": "Search + Read (composed)", "vote": "Vote (C)"}


def load(p):
    p = Path(p)
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()] if p.exists() else []


def short(model):
    return model.split(":")[-1].split("/")[-1].replace(":free", "")


# ------------------------------------------------------------------ scoring

def first_rank(ranked, gold):
    for i, x in enumerate(ranked, 1):
        if x in gold:
            return i
    return None


FILES = {}  # (repo, sha) -> set of source paths, filled in main()


def score(inst, pred):
    pred = pred or {"files": [], "functions": []}
    files = [f.strip() for f in pred.get("files", [])][:5]
    known = FILES.get((inst["repo"], inst["base_commit"]))
    funcs = [resolve_func(f, known) for f in pred.get("functions", [])][:5]
    gf = set(inst["gt_files"])
    gfn = {norm_func(f) for f in inst["gt_functions"]}
    return {"file_rank": first_rank(files, gf),
            "file_all5": gf <= set(files),
            "func_rank": first_rank(funcs, gfn) if gfn else None,
            "has_func": bool(gfn)}


def summarize(rows):
    n = len(rows)
    if not n:
        return None
    s = {"n": n, "valid": sum(r["valid"] for r in rows) / n}
    for k in KS:
        s[f"file@{k}"] = sum(1 for r in rows if r["file_rank"] and r["file_rank"] <= k) / n
    s["file_all@5"] = sum(r["file_all5"] for r in rows) / n
    s["file_mrr"] = sum(1 / r["file_rank"] for r in rows if r["file_rank"]) / n
    fr = [r for r in rows if r["has_func"]]
    s["n_func"] = len(fr)
    for k in KS:
        s[f"func@{k}"] = (sum(1 for r in fr if r["func_rank"] and r["func_rank"] <= k) / len(fr)) if fr else None
    s["func_mrr"] = (sum(1 / r["func_rank"] for r in fr if r["func_rank"]) / len(fr)) if fr else None
    return s


def boot_ci(values, iters=2000, seed=0):
    if not values:
        return (None, None)
    rng = random.Random(seed)
    n = len(values)
    means = sorted(sum(rng.choice(values) for _ in range(n)) / n for _ in range(iters))
    return (means[int(0.025 * iters)], means[int(0.975 * iters) - 1])


def sign_test(wins, losses):
    n = wins + losses
    if n == 0:
        return 1.0
    k = min(wins, losses)
    p = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * p)


# ------------------------------------------------------------------ vote (technique C)

def borda(preds, known=None):
    """Combine ranked lists: an item at rank r of a list scores 5 - r + 1; highest total wins."""
    fs, fn = Counter(), Counter()
    for p in preds:
        if not p:
            continue
        for r, f in enumerate(p.get("files", [])[:5]):
            fs[f.strip()] += 5 - r
        for r, f in enumerate(p.get("functions", [])[:5]):
            fn[resolve_func(f, known)] += 5 - r
    if not fs:
        return None
    return {"files": [f for f, _ in fs.most_common(5)], "functions": [f for f, _ in fn.most_common(5)]}


# ------------------------------------------------------------------ failure classification

def classify(inst, row, files_at_commit, func_exists):
    """One cause per failed bug (function level if the fix is in a function, else file level)."""
    if not row["valid"]:
        err = row.get("error") or "unparseable"
        if err in ("over_cap", "too_large"):
            return "F0 cannot run: prompt over the size cap"
        if err == "truncated":
            return "F1 no answer: reasoning ran out of tokens"
        if err == "tool_use_failed":
            return "F1 no answer: called a tool that does not exist"
        return "F1 no answer: empty or unparseable output"
    pred = row["prediction"]
    files = [f.strip() for f in pred.get("files", [])][:5]
    if not row["file_rank"]:
        if files_at_commit and files and not any(f in files_at_commit for f in files):
            return "F2 wrong file: every named path is invented"
        gold_dirs = {g.rsplit("/", 1)[0] for g in inst["gt_files"]}
        if any(f.rsplit("/", 1)[0] in gold_dirs for f in files):
            return "F3 wrong file: right package, wrong module"
        return "F4 wrong file: wrong part of the codebase"
    if row["has_func"] and not row["func_rank"]:
        known = FILES.get((inst["repo"], inst["base_commit"]))
        funcs = [resolve_func(f, known) for f in pred.get("functions", [])][:5]
        in_gold_file = [f for f in funcs if f.split("::")[0] in set(inst["gt_files"])]
        if not in_gold_file:
            return "F5 right file, but no function named in it"
        if func_exists is not None and not any(func_exists(inst, f) for f in in_gold_file):
            return "F6 right file, function names invented"
        return "F7 right file, wrong (existing) function"
    if not row["file_all5"]:
        return "F8 partial: found only some of the changed files"
    return None


# ------------------------------------------------------------------ main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--new", default="data/eval_new.jsonl")
    ap.add_argument("--old", default="data/eval_old.jsonl")
    ap.add_argument("--runs", default="results/runs.jsonl")
    ap.add_argument("--cost", default="results/cost_log_v2.csv")
    ap.add_argument("--out", default="results/analysis")
    ap.add_argument("--repos-dir", default="repos")
    ap.add_argument("--no-figures", action="store_true")
    ap.add_argument("--models", nargs="+", default=["google:gemma-4-31b-it", "groq:openai/gpt-oss-20b",
                    "groq:qwen/qwen3.8-27b", "nvidia:nvidia/nemotron-3.5-lightning-30b-a3b"],
                    help="models in the study (test calls to others are ignored)")
    A = ap.parse_args()
    out = Path(A.out)
    out.mkdir(parents=True, exist_ok=True)

    new = {i["instance_id"]: i for i in load(A.new)}
    old = {i["instance_id"]: i for i in load(A.old)}
    allinst = {**new, **old}

    # project size at the bug's commit
    sizes = {}
    for f in Path("results/trees").glob("*.json"):
        a, b, sha = f.stem.split("__")
        sizes[(f"{a}/{b}", sha)] = json.loads(f.read_text())
    FILES.update({k: set(v) for k, v in sizes.items()})

    def nfiles(inst):
        t = sizes.get((inst["repo"], inst["base_commit"]))
        return len(t) if t is not None else None

    # latest record per (instance, model, technique, run)
    latest = {}
    for r in load(A.runs):
        if r["instance_id"] in allinst and r["model"] in A.models:
            latest[(r["instance_id"], r["model"], r["technique"], r["run"])] = r

    models = sorted({k[1] for k in latest})
    rows = defaultdict(list)          # (model, technique, run) -> scored rows
    for (iid, model, tech, run), r in latest.items():
        inst = allinst[iid]
        sc = score(inst, r["prediction"])
        sc.update({"iid": iid, "valid": r["prediction"] is not None, "error": r.get("error"),
                   "prediction": r["prediction"], "leak": bool(inst.get("file_named_in_issue")),
                   "period": inst.get("period", "2025+"), "repo": inst["repo"],
                   "traceback": inst.get("has_traceback"), "multi": len(inst["gt_files"]) > 1,
                   "size": nfiles(inst), "date": (inst.get("issue_created_at") or "")[:10], "row": r})
        rows[(model, tech, run)].append(sc)

    # vote: Borda over all models' run-1 baseline answers, on instances every model has
    base_by_inst = defaultdict(dict)
    for (model, tech, run), rs in rows.items():
        if tech == "baseline" and run == 1:
            for r in rs:
                base_by_inst[r["iid"]][model] = r["prediction"]
    vote_models = [m for m in models if any(m in d for d in base_by_inst.values())]
    for iid, d in base_by_inst.items():
        if len(d) == len(vote_models) and len(vote_models) >= 2:
            inst = allinst[iid]
            p = borda(d.values(), FILES.get((inst["repo"], inst["base_commit"])))
            sc = score(inst, p)
            sc.update({"iid": iid, "valid": p is not None, "error": None, "prediction": p,
                       "leak": bool(inst.get("file_named_in_issue")), "period": inst.get("period", "2025+"),
                       "repo": inst["repo"], "traceback": inst.get("has_traceback"),
                       "multi": len(inst["gt_files"]) > 1, "size": nfiles(inst), "row": {}})
            rows[("vote(all models)", "vote", 1)].append(sc)

    S = {"models": models, "n_new": len(new), "n_old": len(old)}
    md = []

    def table(title, header, body):
        md.append(f"\n### {title}\n")
        md.append("| " + " | ".join(header) + " |")
        md.append("|" + "|".join("---" for _ in header) + "|")
        for b in body:
            md.append("| " + " | ".join("" if v is None else str(v) for v in b) + " |")

    def pct(x):
        return "" if x is None else f"{100 * x:.0f}%"

    # ---- 1. main table on the 2025+ set
    main_rows, S["main"] = [], {}
    for (model, tech, run), rs in sorted(rows.items(), key=lambda kv: (kv[0][0], ORDER.index(kv[0][1]) if kv[0][1] in ORDER else 99)):
        if run != 1:
            continue
        rs_new = [r for r in rs if r["period"] == "2025+"]
        s_all = summarize(rs_new)
        fair = [r for r in rs_new if not r["leak"]]
        s_fair = summarize(fair)
        if not s_all:
            continue
        prim_vals = [1.0 if (r["func_rank"] == 1) else 0.0 for r in fair if r["has_func"]]
        ci = boot_ci(prim_vals)
        S["main"][f"{model}|{tech}"] = {"all": s_all, "fair": s_fair, "primary": s_fair and s_fair["func@1"],
                                         "primary_ci": ci}
        main_rows.append([short(model), LABEL.get(tech, tech), s_all["n"], pct(s_all["valid"]),
                          pct(s_all["file@1"]), pct(s_all["file@5"]), pct(s_all["file_all@5"]),
                          f"{s_all['file_mrr']:.2f}", pct(s_all["func@1"]),
                          f"{pct(s_fair and s_fair['func@1'])} [{pct(ci[0])}–{pct(ci[1])}]"])
    table("Main results, 2025+ bugs (run 1)",
          ["Model", "Technique", "n", "Valid", "File@1", "File@5", "All files@5", "File MRR",
           "Func@1", "PRIMARY: Func@1, fair subset [95% CI]"], main_rows)

    # ---- 2. paired comparison vs baseline (same bugs, same model)
    pair_rows, S["paired"] = [], {}
    for (model, tech, run), rs in rows.items():
        if tech in ("baseline", "vote") or run != 1:
            continue
        base = {r["iid"]: r for r in rows.get((model, "baseline", 1), [])}
        w = l = 0
        for r in rs:
            b = base.get(r["iid"])
            if not b or r["period"] != "2025+" or r["leak"] or not r["has_func"]:
                continue
            got, had = r["func_rank"] == 1, b["func_rank"] == 1
            w += got and not had
            l += had and not got
        S["paired"][f"{model}|{tech}"] = {"wins": w, "losses": l, "p": sign_test(w, l)}
        pair_rows.append([short(model), LABEL.get(tech, tech), w, l, f"{sign_test(w, l):.3f}"])
    table("Paired comparison with the baseline (primary metric, same bugs): fixed / broken / sign-test p",
          ["Model", "Technique", "Fixed", "Broken", "p"], sorted(pair_rows))

    # ---- 2b. secondary paired tests: other metrics and the large-project subset,
    # with the paired difference and its 95% bootstrap interval, and Holm-adjusted p
    # across techniques of one model (several comparisons share one baseline).
    def paired(model, tech, metric, keep, against="baseline"):
        base = {r["iid"]: r for r in rows.get((model, against, 1), [])}
        diffs, w, l = [], 0, 0
        for r in rows.get((model, tech, 1), []):
            b = base.get(r["iid"])
            if not b or r["period"] != "2025+" or not keep(r):
                continue
            if metric == "func@1" and not r["has_func"]:
                continue
            got = (r["func_rank"] == 1) if metric == "func@1" else (r["file_rank"] == 1)
            had = (b["func_rank"] == 1) if metric == "func@1" else (b["file_rank"] == 1)
            w += got and not had
            l += had and not got
            diffs.append(int(got) - int(had))
        lo, hi = boot_ci(diffs)
        return {"n": len(diffs), "wins": w, "losses": l, "p": sign_test(w, l),
                "diff": (sum(diffs) / len(diffs)) if diffs else None, "ci": [lo, hi]}

    def holm(ps):
        order = sorted(range(len(ps)), key=lambda i: ps[i])
        adj, run = [0.0] * len(ps), 0.0
        for rank, i in enumerate(order):
            run = max(run, min(1.0, (len(ps) - rank) * ps[i]))
            adj[i] = run
        return adj

    large = lambda r: (r["size"] or 0) > 200
    tests = [("File@1, all bugs", "file@1", lambda r: True),
             ("Func@1, fair bugs (primary)", "func@1", lambda r: not r["leak"]),
             ("File@1, projects > 200 files", "file@1", large),
             ("Func@1, projects > 200 files", "func@1", large)]
    sec_rows, S["paired_secondary"] = [], {}
    for model in models:
        techs = [t for t in ORDER if t not in ("baseline", "vote") and (model, t, 1) in rows]
        for label, metric, keep in tests:
            res = [paired(model, t, metric, keep) for t in techs]
            adj = holm([x["p"] for x in res])
            for t, x, a in zip(techs, res, adj):
                x["p_holm"] = a
                S["paired_secondary"][f"{model}|{t}|{label}"] = x
                if x["diff"] is None:
                    continue
                sec_rows.append([short(model), LABEL.get(t, t), label, x["n"], x["wins"], x["losses"],
                                 f"{x['diff'] * 100:+.0f} pts [{x['ci'][0] * 100:+.0f}, {x['ci'][1] * 100:+.0f}]",
                                 f"{x['p']:.3f}", f"{a:.3f}"])
    table("Paired tests against the baseline: difference with 95% CI, sign-test p and Holm-adjusted p",
          ["Model", "Technique", "Metric and subset", "Bugs", "Fixed", "Broken",
           "Difference [95% CI]", "p", "p (Holm)"], sec_rows)

    # composition: does Search + Read beat each of its parts on the same bugs?
    comp_rows, S["composition"] = [], {}
    for model in models:
        if (model, "search_read", 1) not in rows:
            continue
        for against in ("search", "read"):
            if (model, against, 1) not in rows:
                continue
            for label, metric, keep in tests:
                x = paired(model, "search_read", metric, keep, against=against)
                S["composition"][f"{model}|vs {against}|{label}"] = x
                if x["diff"] is None:
                    continue
                comp_rows.append([short(model), f"vs {LABEL.get(against, against)}", label, x["n"],
                                  x["wins"], x["losses"],
                                  f"{x['diff'] * 100:+.0f} pts [{x['ci'][0] * 100:+.0f}, {x['ci'][1] * 100:+.0f}]",
                                  f"{x['p']:.3f}"])
    if comp_rows:
        table("Composition: Search + Read compared with each of its parts (paired, same bugs)",
              ["Model", "Compared with", "Metric and subset", "Bugs", "Better", "Worse",
               "Difference [95% CI]", "p"], comp_rows)

    # power note: bugs needed to detect the observed primary gain (paired, 80% power, alpha .05)
    S["power_note"] = {}
    for model in models:
        for t in ORDER:
            x = S["paired"].get(f"{model}|{t}")
            if not x or x["wins"] + x["losses"] == 0:
                continue
            n_fair = len([r for r in rows.get((model, t, 1), []) if r["period"] == "2025+" and not r["leak"] and r["has_func"]])
            disc = (x["wins"] + x["losses"]) / max(1, n_fair)      # share of bugs that change
            pw = x["wins"] / (x["wins"] + x["losses"])
            if pw <= 0.5 or disc == 0:
                continue
            # McNemar normal approximation: discordant pairs needed, then total bugs
            k = ((1.96 * 0.5 + 0.84 * math.sqrt(pw * (1 - pw))) / (pw - 0.5)) ** 2
            S["power_note"][f"{model}|{t}"] = {"discordant_needed": math.ceil(k), "bugs_needed": math.ceil(k / disc)}
    if S["power_note"]:
        table("Sample size needed for the primary-metric gain to reach p < 0.05 (80% power, approximate)",
              ["Model", "Technique", "Changed bugs needed", "Fair bugs needed"],
              [[short(k.split("|")[0]), LABEL.get(k.split("|")[1], k.split("|")[1]), v["discordant_needed"], v["bugs_needed"]]
               for k, v in S["power_note"].items()])

    # ---- 3. splits (baseline, run 1)
    def split_table(name, key, labels):
        body, store = [], {}
        for (model, tech, run), rs in sorted(rows.items()):
            if tech not in ("baseline", "search") or run != 1:
                continue
            for lab, pred in labels:
                sub = [r for r in rs if pred(r)]
                s = summarize(sub)
                if s:
                    store[f"{model}|{tech}|{lab}"] = s
                    body.append([short(model), LABEL[tech], lab, s["n"], pct(s["valid"]),
                                 pct(s["file@1"]), pct(s["func@1"])])
        S[key] = store
        table(name, ["Model", "Technique", "Group", "n", "Valid", "File@1", "Func@1"], body)

    split_table("By whether the report names the buggy file (2025+)", "split_leak",
                [("names the file", lambda r: r["period"] == "2025+" and r["leak"]),
                 ("does not (fair)", lambda r: r["period"] == "2025+" and not r["leak"])])
    split_table("By error message (traceback) in the report (2025+)", "split_traceback",
                [("has traceback", lambda r: r["period"] == "2025+" and r["traceback"]),
                 ("no traceback", lambda r: r["period"] == "2025+" and not r["traceback"])])
    split_table("By number of files the fix changed (2025+)", "split_multi",
                [("1 file", lambda r: r["period"] == "2025+" and not r["multi"]),
                 ("2-3 files", lambda r: r["period"] == "2025+" and r["multi"])])
    split_table("By project size: source files at the bug's commit (2025+)", "split_size",
                [("small (<75)", lambda r: r["period"] == "2025+" and r["size"] and r["size"] < 75),
                 ("medium (75-200)", lambda r: r["period"] == "2025+" and r["size"] and 75 <= r["size"] <= 200),
                 ("large (>200)", lambda r: r["period"] == "2025+" and r["size"] and r["size"] > 200)])
    split_table("Memorization check: old (2022-23) vs new (2025+) bugs, same 4 projects", "split_period",
                [("2022-23", lambda r: r["period"] == "2022-23"),
                 ("2025+ (same 4 projects)", lambda r: r["period"] == "2025+" and r["repo"] in
                  {i["repo"] for i in old.values()})])
    by_repo = sorted({i["repo"] for i in new.values()})
    # bug date: a second memorization check, and a direct one for any model whose training
    # cutoff falls inside the benchmark window (Nemotron 3.5: pre-training data to Sep 2025)
    split_table("By when the bug was reported (2025+); Nemotron 3.5 pre-training cutoff = Sep 2025", "split_date",
                [("Feb-Aug 2025", lambda r: r["period"] == "2025+" and r["date"] and r["date"] < "2025-09-01"),
                 ("Sep-Dec 2025", lambda r: r["period"] == "2025+" and "2025-09-01" <= r["date"] < "2026-01-01"),
                 ("2026", lambda r: r["period"] == "2025+" and r["date"] >= "2026-01-01")])
    split_table("By project (2025+)", "split_repo",
                [(rp, (lambda rp: lambda r: r["period"] == "2025+" and r["repo"] == rp)(rp)) for rp in by_repo])

    # ---- 4. determinism across runs 1-3 (temperature 0)
    det_rows, S["determinism"] = [], {}
    for (model, tech, run), rs in rows.items():
        if run != 1:
            continue
        others = [rows.get((model, tech, k)) for k in (2, 3)]
        if not all(others):
            continue
        by = [{r["iid"]: r for r in x} for x in [rs] + others]
        common = set(by[0]) & set(by[1]) & set(by[2])
        same = sum(1 for i in common if by[0][i]["prediction"] == by[1][i]["prediction"] == by[2][i]["prediction"])
        f1 = [summarize([b[i] for i in common])["file@1"] for b in by] if common else []
        mean = sum(f1) / 3 if f1 else 0
        sd = (sum((x - mean) ** 2 for x in f1) / 2) ** 0.5 if f1 else 0
        S["determinism"][f"{model}|{tech}"] = {"n": len(common), "identical": same, "file@1_runs": f1, "sd": sd}
        det_rows.append([short(model), LABEL.get(tech, tech), len(common), pct(same / len(common) if common else None),
                         " / ".join(pct(x) for x in f1), f"{100 * sd:.1f} pts"])
    table("Run-to-run variation at temperature 0 (runs 1-3)",
          ["Model", "Technique", "Bugs", "Identical answers", "File@1 per run", "Std. dev."], det_rows)

    # ---- 5. ablations
    abl, S["ablation"] = [], {}
    for model in models:
        for full, part, what in (("search", "search_paths", "function lists in Search"),
                                 ("check", "check_nocode", "showing code in Check")):
            a = S["main"].get(f"{model}|{full}")
            b = S["main"].get(f"{model}|{part}")
            if a and b and a["primary"] is not None and b["primary"] is not None:
                S["ablation"][f"{model}|{what}"] = a["primary"] - b["primary"]
                abl.append([short(model), what, pct(b["primary"]), pct(a["primary"]),
                            f"{100 * (a['primary'] - b['primary']):+.0f} pts"])
        rs = rows.get((model, "read", 1), [])
        if rs:  # read: step-1 answer vs final answer
            fair = [r for r in rs if r["period"] == "2025+" and not r["leak"] and r["has_func"]]
            s1 = [score(allinst[r["iid"]], r["row"].get("step1_prediction")) for r in fair]
            if fair:
                v1 = sum(1 for x in s1 if x["func_rank"] == 1) / len(fair)
                v2 = sum(1 for r in fair if r["func_rank"] == 1) / len(fair)
                S["ablation"][f"{model}|second step of Read"] = v2 - v1
                abl.append([short(model), "second step of Read (seeing function lists)", pct(v1), pct(v2),
                            f"{100 * (v2 - v1):+.0f} pts"])
    table("Ablations (primary metric)", ["Model", "Component removed / added", "Without", "With", "Effect"], abl)

    # retrieval quality for Search
    for model in models:
        rs = rows.get((model, "search", 1), [])
        if rs:
            hits = [r["row"].get("retrieval_hit_at_10") for r in rs if r["period"] == "2025+"]
            S.setdefault("retrieval_hit@10", {})[model] = sum(bool(h) for h in hits) / len(hits)

    # ---- 6. failure classification
    repo_cache = {}
    def func_exists(inst, fn):
        try:
            from repo_code import RepoCode, function_index
            if inst["repo"] not in repo_cache:
                if not (Path(A.repos_dir) / inst["repo"].replace("/", "__")).exists():
                    return None
                repo_cache[inst["repo"]] = RepoCode(inst["repo"], root=A.repos_dir)
            path, _, qual = fn.partition("::")
            names = {n for n, *_ in function_index(repo_cache[inst["repo"]].read(inst["base_commit"], path))}
            return qual in names
        except Exception:
            return None
    fail_rows, S["failures"] = [], {}
    for (model, tech, run), rs in sorted(rows.items()):
        if run != 1 or tech not in ("baseline", "search", "read", "check", "examples", "search_read", "vote"):
            continue
        c = Counter()
        for r in rs:
            if r["period"] != "2025+":
                continue
            inst = allinst[r["iid"]]
            files = sizes.get((inst["repo"], inst["base_commit"]))
            cause = classify(inst, r, set(files) if files else None, func_exists)
            c[cause or "OK success"] += 1
        S["failures"][f"{model}|{tech}"] = dict(c)
        for cause, n in sorted(c.items()):
            fail_rows.append([short(model), LABEL.get(tech, tech), cause, n])
    table("Failure classification (2025+ bugs, run 1): one cause per bug", ["Model", "Technique", "Cause", "Bugs"], fail_rows)

    # ---- 7. cost per success
    cost = defaultdict(lambda: {"calls": 0, "tokens": 0, "wall": 0.0})
    if Path(A.cost).exists():
        # one row per (bug, model, technique, step) of run 1: re-runs read the cache and log the
        # same call again, so keep the first real (uncached) record, else the cached copy.
        # Calls that never ran (over the size cap) cost nothing.
        once = {}
        for r in csv.DictReader(open(A.cost)):
            if r["instance_id"] not in new or r["model"] not in A.models or str(r["run"]) != "1":
                continue
            if r.get("error") == "over_cap":
                continue
            key = (r["instance_id"], r["model"], r["technique"], r["step"])
            if key not in once or (once[key]["cached"] == "True" and r["cached"] != "True"):
                once[key] = r
        for (iid, model, tech, step), r in once.items():
            k = f"{model}|{tech}"
            cost[k]["calls"] += 1
            cost[k]["tokens"] += int(r["total_tokens"] or 0) or int(r["est_prompt_tokens"] or 0)
            cost[k]["wall"] += float(r["wall_clock_s"] or 0)
    cost_rows, S["cost"] = [], {}
    for k, c in sorted(cost.items()):
        m = S["main"].get(k)
        if not m:
            continue
        succ = round(m["all"]["file@1"] * m["all"]["n"])
        fsucc = round((m["all"]["func@1"] or 0) * m["all"]["n_func"])
        S["cost"][k] = {**c, "file_successes": succ, "func_successes": fsucc,
                        "tokens_per_file_success": c["tokens"] / succ if succ else None,
                        "tokens_per_func_success": c["tokens"] / fsucc if fsucc else None}
        model, tech = k.split("|")
        cost_rows.append([short(model), LABEL.get(tech, tech), c["calls"], f"{c['tokens']:,}",
                          f"{c['tokens'] / max(1, m['all']['n']):,.0f}",
                          f"{c['tokens'] / succ:,.0f}" if succ else "-",
                          f"{c['tokens'] / fsucc:,.0f}" if fsucc else "-"])
    table("Cost (2025+ bugs, run 1: each call counted once, over-cap prompts cost nothing)",
          ["Model", "Technique", "Calls", "Tokens", "Tokens/bug", "Tokens per correct file", "Tokens per correct function"],
          cost_rows)

    (out / "summary.json").write_text(json.dumps(S, indent=1, default=str))
    (out / "tables.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))
    if not A.no_figures:
        figures(S, rows, models, out)
    print(f"\nWrote {out}/summary.json, {out}/tables.md and figures")


# ------------------------------------------------------------------ figures

BLUE, ORANGE, AQUA, GRAY = "#257de0", "#f47230", "#00b894", "#9a9a9a"
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"


def _style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.spines["left"].set_color(GRID)
    ax.spines["bottom"].set_color(INK2)
    ax.tick_params(colors=INK2, labelsize=9)
    ax.yaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def figures(S, rows, models, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    # Fig 1: primary metric per technique, one panel per model (small multiples, same scale)
    main_models = [m for m in models if any(f"{m}|{t}" in S["main"] for t in ORDER if t not in ("baseline", "vote"))]
    if main_models:
        fig, axes = plt.subplots(1, len(main_models), figsize=(3.6 * len(main_models), 3.2), sharey=True, squeeze=False)
        for ax, m in zip(axes[0], main_models):
            techs = [t for t in ORDER if f"{m}|{t}" in S["main"] and S["main"][f"{m}|{t}"]["primary"] is not None]
            vals = [S["main"][f"{m}|{t}"]["primary"] * 100 for t in techs]
            cis = [S["main"][f"{m}|{t}"]["primary_ci"] for t in techs]
            colors = [GRAY if t == "baseline" else (BLUE if "abl" not in LABEL[t] and "paths" not in t and "nocode" not in t else "#9cc3f0") for t in techs]
            x = range(len(techs))
            ax.bar(x, vals, color=colors, width=0.62, edgecolor="white", linewidth=2)
            lo = [v - c[0] * 100 if c[0] is not None else 0 for v, c in zip(vals, cis)]
            hi = [c[1] * 100 - v if c[1] is not None else 0 for v, c in zip(vals, cis)]
            ax.errorbar(x, vals, yerr=[lo, hi], fmt="none", ecolor=INK2, elinewidth=1, capsize=2)
            for xi, v in zip(x, vals):
                ax.text(xi, v + 1.5, f"{v:.0f}", ha="center", va="bottom", fontsize=8, color=INK)
            ax.set_xticks(list(x))
            ax.set_xticklabels([LABEL[t].replace(" (abl.)", "*") for t in techs], rotation=35, ha="right", fontsize=8)
            ax.set_title(short(m), fontsize=10, color=INK)
            _style(ax)
        axes[0][0].set_ylabel("Function@1, fair subset (%)", color=INK2, fontsize=9)
        fig.text(0.01, 0.01, "* ablation.  Gray = baseline.  Error bars: 95% bootstrap CI.", fontsize=7, color=INK2)
        fig.tight_layout(rect=(0, 0.04, 1, 1))
        fig.savefig(out / "fig_techniques.png", dpi=200)
        plt.close(fig)

    # Fig 2: baseline file@1 by project size, per model (lines are ordered categories)
    groups = ["small (<75)", "medium (75-200)", "large (>200)"]
    series = []
    for m in models:
        ys = [S.get("split_size", {}).get(f"{m}|baseline|{g}") for g in groups]
        if any(ys):
            series.append((m, ys))
    if series:
        fig, ax = plt.subplots(figsize=(5.2, 3.2))
        pal = [BLUE, ORANGE, AQUA, "#f2a600", "#ee7fac"]
        for (m, ys), col in zip(series, pal):
            xs = [i for i, y in enumerate(ys) if y]
            vals = [ys[i]["file@1"] * 100 for i in xs]
            ax.plot(xs, vals, color=col, linewidth=2, marker="o", markersize=5, label=short(m))
        ax.set_xticks(range(3))
        ax.set_xticklabels(groups, fontsize=9)
        ax.set_ylabel("Baseline File@1 (%)", color=INK2, fontsize=9)
        ax.set_ylim(0, 100)
        _style(ax)
        ax.legend(frameon=False, fontsize=8)
        fig.tight_layout()
        fig.savefig(out / "fig_size.png", dpi=200)
        plt.close(fig)

    # Fig 3: failure causes, stacked horizontal bars per model x technique
    keys = [k for k in S.get("failures", {}) if k.split("|")[1] in ("baseline", "search", "read", "check")]
    if keys:
        causes = sorted({c for k in keys for c in S["failures"][k] if not c.startswith("OK")})
        pal = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647", "#9a9a9a"]
        fig, ax = plt.subplots(figsize=(7.5, 0.42 * len(keys) + 1.6))
        for yi, k in enumerate(keys):
            left = 0
            tot = sum(v for c, v in S["failures"][k].items())
            for ci, c in enumerate(causes):
                v = S["failures"][k].get(c, 0) / tot * 100 if tot else 0
                if v:
                    ax.barh(yi, v, left=left, color=pal[ci % len(pal)], edgecolor="white", linewidth=1.5, height=0.7)
                left += v
        ax.set_yticks(range(len(keys)))
        ax.set_yticklabels([f"{short(k.split('|')[0])} · {LABEL[k.split('|')[1]]}" for k in keys], fontsize=8)
        ax.invert_yaxis()
        ax.set_xlabel("Share of bugs (%); the remainder succeeded", color=INK2, fontsize=9)
        ax.xaxis.grid(True, color=GRID)
        for s in ("top", "right"):
            ax.spines[s].set_visible(False)
        handles = [plt.Rectangle((0, 0), 1, 1, color=pal[i % len(pal)]) for i in range(len(causes))]
        ax.legend(handles, causes, frameon=False, fontsize=7, loc="upper center",
                  bbox_to_anchor=(0.45, -0.18), ncol=2)
        fig.tight_layout()
        fig.savefig(out / "fig_failures.png", dpi=200, bbox_inches="tight")
        plt.close(fig)


if __name__ == "__main__":
    main()
