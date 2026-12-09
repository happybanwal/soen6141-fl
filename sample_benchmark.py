#!/usr/bin/env python3
"""
Draw the evaluation sample from the mined pool (selection rule fixed BEFORE any model runs):

  * per repo, sample K instances uniformly at random with a fixed seed (default K=12, seed=42)
  * instances listed in data/excluded.tsv (manual review) are removed from the pool first,
    so re-running after exclusions deterministically draws replacements

Outputs
  data/benchmark_sample.jsonl   the evaluation set
  data/review.md                one entry per sampled instance, for manual validation
  (prints a per-repo distribution table)

data/excluded.tsv format (one per line):  <instance_id><TAB><reason>
  e.g.  psf__black-5536	not a bug: feature request

Usage
  python sample_benchmark.py                 # K=12 per repo, seed 42
  python sample_benchmark.py --per-repo 10
"""
import argparse
import json
import random
from collections import Counter, defaultdict
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pool", default="data/benchmark.jsonl")
    ap.add_argument("--excluded", default="data/excluded.tsv")
    ap.add_argument("--per-repo", type=int, default=12)
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--out", default="data/benchmark_sample.jsonl")
    ap.add_argument("--review", default="data/review.md")
    args = ap.parse_args()

    pool = [json.loads(l) for l in open(args.pool) if l.strip()]

    excluded = {}
    ex_path = Path(args.excluded)
    if ex_path.exists():
        for line in ex_path.read_text().splitlines():
            if line.strip() and not line.startswith("#"):
                iid, _, reason = line.partition("\t")
                excluded[iid.strip()] = reason.strip() or "unspecified"

    by_repo = defaultdict(list)
    for inst in pool:
        if inst["instance_id"] not in excluded:
            by_repo[inst["repo"]].append(inst)

    rng = random.Random(args.seed)
    sample = []
    for repo in sorted(by_repo):
        insts = sorted(by_repo[repo], key=lambda i: i["issue_number"])  # stable order
        k = min(args.per_repo, len(insts))
        sample.extend(rng.sample(insts, k))

    with open(args.out, "w") as f:
        for inst in sample:
            f.write(json.dumps(inst) + "\n")

    lines = ["# Manual review sheet",
             "",
             "For each instance: is it a real bug, and do the ground-truth files look like "
             "where the bug was fixed? If NOT, add a line to data/excluded.tsv "
             "(instance_id<TAB>reason) and re-run sample_benchmark.py.",
             ""]
    for inst in sample:
        repo, n = inst["repo"], inst["issue_number"]
        lines += [f"## {inst['instance_id']}",
                  f"- Issue: [{inst['issue_title']}](https://github.com/{repo}/issues/{n})",
                  f"- Fix PR: https://github.com/{repo}/pull/{inst['fix_pr']}",
                  f"- Ground-truth files: {', '.join(inst['gt_files'])}",
                  f"- Ground-truth functions: {', '.join(inst['gt_functions']) or '(module-level change)'}",
                  f"- File named in issue: {'YES' if inst['file_named_in_issue'] else 'no'}",
                  ""]
    Path(args.review).write_text("\n".join(lines))

    pool_counts = Counter(i["repo"] for i in pool)
    samp_counts = Counter(i["repo"] for i in sample)
    ex_counts = Counter(iid.rsplit("-", 1)[0].replace("__", "/") for iid in excluded)
    print(f"{'repo':<22}{'pool':>6}{'excluded':>10}{'sampled':>9}{'leaks':>7}")
    for repo in sorted(pool_counts):
        leaks = sum(1 for i in sample if i["repo"] == repo and i["file_named_in_issue"])
        print(f"{repo:<22}{pool_counts[repo]:>6}{ex_counts.get(repo, 0):>10}"
              f"{samp_counts.get(repo, 0):>9}{leaks:>7}")
    print(f"{'TOTAL':<22}{len(pool):>6}{len(excluded):>10}{len(sample):>9}"
          f"{sum(1 for i in sample if i['file_named_in_issue']):>7}")
    print(f"\nWrote {args.out} and {args.review}")


if __name__ == "__main__":
    main()
