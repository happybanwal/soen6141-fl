#!/usr/bin/env python3
"""
Build the final evaluation sets from the mined pools (selection rules fixed before any model runs).

  data/eval_new.jsonl  = the October sample (data/benchmark_sample.jsonl, 48 bugs, 4 projects)
                         + K bugs per NEW project sampled from data_new/benchmark.jsonl
  data/eval_old.jsonl  = K bugs per ORIGINAL project from data_old/benchmark.jsonl (2022-2023),
                         for the memorization (contamination) check
  data/pool_all.jsonl  = every mined 2025+ instance (only used to pick worked examples)

Every instance gets the same extra fields, used to split results:
  period ("2025+" or "2022-23"), has_traceback, n_gt_files, n_source_files (project size at the
  bug's commit), and fix_lines_changed when available.

Sampling: K per project, uniformly at random, seed 42; instances listed in
data/excluded.tsv (manual review: id<TAB>reason) are removed first.

Usage:
  python3 make_sets.py --new-repos pallets/flask python-poetry/poetry matplotlib/matplotlib sympy/sympy
"""
import argparse
import json
import random
import re
from collections import Counter, defaultdict
from pathlib import Path

TRACEBACK_RE = re.compile(r'Traceback \(most recent call last\)|File "[^"]+", line \d+')


def load(path):
    p = Path(path)
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()] if p.exists() else []


def excluded(path="data/excluded.tsv"):
    out = {}
    p = Path(path)
    if p.exists():
        for line in p.read_text().splitlines():
            if line.strip() and not line.startswith("#"):
                iid, _, reason = line.partition("\t")
                out[iid.strip()] = reason.strip() or "unspecified"
    return out


def enrich(inst, period, sizes):
    text = inst["issue_title"] + "\n" + inst["issue_body"]
    inst["period"] = period
    inst.setdefault("has_traceback", bool(TRACEBACK_RE.search(text)))
    inst.setdefault("n_gt_files", len(inst["gt_files"]))
    n = sizes.get((inst["repo"], inst["base_commit"]))
    if n is not None:
        inst["n_source_files"] = n
    return inst


def sample(pool, repos, k, seed, skip, start=None):
    """K per project, seed fixed. Exclusions never reshuffle the sample: the first draw
    ignores them; excluded bugs are then dropped and replaced, one for one, by a second
    seeded draw from the project's remaining bugs. `start` = an existing sample to keep."""
    by_repo = defaultdict(list)
    for i in pool:
        if i["repo"] in repos:
            by_repo[i["repo"]].append(i)
    rng = random.Random(seed)
    first = defaultdict(list)
    if start is not None:
        for i in start:
            first[i["repo"]].append(i)
    else:
        for repo in sorted(by_repo):
            items = sorted(by_repo[repo], key=lambda i: i["issue_number"])
            first[repo] = rng.sample(items, min(k, len(items)))
    out = []
    for repo in sorted(set(by_repo) | set(first)):
        kept = [i for i in first[repo] if i["instance_id"] not in skip]
        chosen = {i["instance_id"] for i in first[repo]}
        rest = sorted((i for i in by_repo[repo] if i["instance_id"] not in chosen
                       and i["instance_id"] not in skip), key=lambda i: i["issue_number"])
        need = max(0, min(k, len(first[repo])) - len(kept))
        fill = random.Random(f"{seed}-{repo}").sample(rest, min(need, len(rest)))
        for f in fill:
            f["replacement"] = True
        out.extend(kept + fill)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--new-repos", nargs="+", required=True, help="the new projects to include")
    ap.add_argument("--k-new", type=int, default=8)
    ap.add_argument("--k-old", type=int, default=8)
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    skip = excluded()
    sizes = {}
    for f in Path("results/trees").glob("*.json"):
        repo_a, repo_b, sha = f.stem.split("__")
        sizes[(f"{repo_a}/{repo_b}", sha)] = len(json.loads(f.read_text()))

    oct_sample = load("data/benchmark_sample.jsonl")
    october = sample(load("data/benchmark.jsonl"), {i["repo"] for i in oct_sample}, 12, args.seed,
                     skip, start=oct_sample)
    new_pool = load("data_new/benchmark.jsonl")
    new = sample(new_pool, set(args.new_repos), args.k_new, args.seed, skip)
    eval_new = [enrich(i, "2025+", sizes) for i in october + new]

    old_pool = load("data_old/benchmark.jsonl")
    old_repos = sorted({i["repo"] for i in october})
    eval_old = [enrich(i, "2022-23", sizes) for i in sample(old_pool, set(old_repos), args.k_old,
                                                             args.seed, skip)]

    pool_all = load("data/benchmark.jsonl") + [i for i in new_pool if i["repo"] in args.new_repos]

    for name, rows in (("eval_new", eval_new), ("eval_old", eval_old), ("pool_all", pool_all)):
        with open(f"data/{name}.jsonl", "w") as f:
            for r in rows:
                f.write(json.dumps(r) + "\n")

    review = ["# Manual review sheet (new and old bugs)", "",
              "Is it a real bug, and do the ground-truth files look like where it was fixed? "
              "If NOT, add `instance_id<TAB>reason` to data/excluded.tsv and re-run this script.", ""]
    for inst in [i for i in october if i.get("replacement")] + new + eval_old:
        r, n = inst["repo"], inst["issue_number"]
        review += [f"## {inst['instance_id']}  ({inst['period']})",
                   f"- Issue: [{inst['issue_title']}](https://github.com/{r}/issues/{n})",
                   f"- Fix PR: https://github.com/{r}/pull/{inst['fix_pr']}",
                   f"- Ground-truth files: {', '.join(inst['gt_files'])}",
                   f"- Ground-truth functions: {', '.join(inst['gt_functions']) or '(module-level)'}",
                   ""]
    Path("data/review_final.md").write_text("\n".join(review))

    print("eval_new:", dict(Counter(i["repo"] for i in eval_new)), "total", len(eval_new))
    print("eval_old:", dict(Counter(i["repo"] for i in eval_old)), "total", len(eval_old))
    print("pool_all:", len(pool_all), "| excluded:", len(skip),
          "| replacements added:", sum(1 for i in eval_new + eval_old if i.get("replacement")))
    print("wrote data/eval_new.jsonl, data/eval_old.jsonl, data/pool_all.jsonl, data/review_final.md")


if __name__ == "__main__":
    main()
