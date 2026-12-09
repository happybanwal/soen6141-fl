#!/usr/bin/env python3
"""
Find worked examples for the report: fair bugs (report does not name the file) where
Search + Read found the right function at rank 1 and the baseline did not.
No API calls - reads only data/ and results/.

Usage:  python3 find_example.py [--model google:gemma-4-31b-it] [--top 5]
Writes: results/worked_examples.md
"""
import argparse
from pathlib import Path

import analyze as an

TECHS = ["baseline", "search", "read", "search_read"]


def top1(pred, key, inst):
    if not pred or not pred.get(key):
        return "-"
    x = pred[key][0].strip()
    if key == "functions":
        x = an.resolve_func(x, an.FILES.get((inst["repo"], inst["base_commit"])))
    return x


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bench", default="data/eval_new_plus_ext.jsonl")
    ap.add_argument("--runs", default="results/runs.jsonl")
    ap.add_argument("--model", default="google:gemma-4-31b-it")
    ap.add_argument("--top", type=int, default=5)
    A = ap.parse_args()

    insts = {i["instance_id"]: i for i in an.load(A.bench)}
    for f in Path("results/trees").glob("*.json"):
        a, b, sha = f.stem.split("__")
        an.FILES[(f"{a}/{b}", sha)] = set(an.json.loads(f.read_text()))

    rec = {}
    for r in an.load(A.runs):
        if r["instance_id"] in insts and r["model"] == A.model and r["run"] == 1 and r["technique"] in TECHS:
            rec[(r["instance_id"], r["technique"])] = r

    cands = []
    for iid, inst in insts.items():
        if inst.get("file_named_in_issue") or not inst.get("gt_functions"):
            continue
        if any((iid, t) not in rec for t in TECHS):
            continue
        sc = {t: an.score(inst, rec[(iid, t)]["prediction"]) for t in TECHS}
        if sc["search_read"]["func_rank"] != 1 or sc["baseline"]["func_rank"] == 1:
            continue
        # the clearest story: search finds the file but not the function, read alone misses the file
        story = (sc["search"]["file_rank"] == 1) + (sc["search"]["func_rank"] != 1) + (sc["read"]["file_rank"] != 1)
        nfiles = len(an.FILES.get((inst["repo"], inst["base_commit"]), ()))
        cands.append((-story, len(inst["issue_body"]), iid, inst, sc, nfiles))

    cands.sort(key=lambda c: (c[0], c[1]))
    out = [f"# Worked examples ({an.short(A.model)}, fair bugs, Search+Read right at rank 1, baseline not)\n",
           f"{len(cands)} candidate bugs found.\n"]
    for _, _, iid, inst, sc, nfiles in cands[:A.top]:
        body = " ".join(inst["issue_body"].split())[:600]
        out.append(f"\n## {iid}  ({inst['repo']}, {nfiles} source files, reported {inst.get('issue_created_at', '')[:10]})\n")
        out.append(f"**Issue title:** {inst['issue_title']}\n")
        out.append(f"**Issue body (first 600 chars):** {body}\n")
        out.append(f"**Real fix:** files {inst['gt_files']}; functions {inst['gt_functions']}\n")
        out.append("| Technique | Top file | Right? | Top function | Right? | Error |")
        out.append("|---|---|---|---|---|---|")
        for t in TECHS:
            r = rec[(iid, t)]
            p, s = r["prediction"], sc[t]
            out.append(f"| {an.LABEL[t]} | `{top1(p, 'files', inst)}` | {'yes' if s['file_rank'] == 1 else 'no'} "
                       f"| `{top1(p, 'functions', inst)}` | {'yes' if s['func_rank'] == 1 else 'no'} | {r.get('error') or ''} |")
        s1 = rec[(iid, "search_read")].get("step1_prediction")
        if s1:
            out.append(f"\nSearch+Read step 1 picked files {s1.get('files', [])[:3]}, "
                       f"step-1 top function `{top1(s1, 'functions', inst)}`\n")
    Path("results").mkdir(exist_ok=True)
    Path("results/worked_examples.md").write_text("\n".join(out) + "\n")
    print("\n".join(out))
    print("\nSaved results/worked_examples.md")


if __name__ == "__main__":
    main()
