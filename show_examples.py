#!/usr/bin/env python3
"""Print real examples from the baseline run: the bug, the correct answer, and each AI's guesses.
Usage:  python3 show_examples.py
"""
import json

bench = {}
for line in open("data/benchmark_sample.jsonl"):
    if line.strip():
        i = json.loads(line)
        bench[i["instance_id"]] = i

preds = {}
for line in open("results/predictions.jsonl"):
    if line.strip():
        p = json.loads(line)
        preds[(p["instance_id"], p["model"])] = p["prediction"]

models = sorted({m for _, m in preds})


def rank(guesses, gold):
    for n, g in enumerate(guesses, 1):
        if g.strip() in gold:
            return n
    return None


def show(iid, label):
    i = bench[iid]
    print("=" * 70)
    print(f"[{label}]  {iid}   https://github.com/{i['repo']}/issues/{i['issue_number']}")
    print(f"Bug report title : {i['issue_title']}")
    body = " ".join(i["issue_body"].split())[:220]
    print(f"Bug report start : {body}...")
    print(f"Filename in report? {'YES' if i['file_named_in_issue'] else 'no'}")
    print(f"CORRECT file(s)  : {', '.join(i['gt_files'])}")
    print(f"CORRECT function : {', '.join(i['gt_functions']) or '(outside any function)'}")
    for m in models:
        p = preds.get((iid, m))
        if not p:
            print(f"  {m}: NO USABLE ANSWER")
            continue
        r = rank(p["files"], set(i["gt_files"]))
        print(f"  {m} guessed files: {p['files']}")
        print(f"      -> correct file at position: {r or 'not in top 5'}")
        print(f"     guessed functions: {p['functions'][:3]}")


# Pick examples automatically: no filename hint, short title
fair = [iid for iid, i in bench.items() if not i["file_named_in_issue"]]
qwen = next((m for m in models if "qwen" in m), models[-1])

good = [iid for iid in fair
        if preds.get((iid, qwen)) and rank(preds[(iid, qwen)]["files"], set(bench[iid]["gt_files"])) == 1]
miss = [iid for iid in fair
        if preds.get((iid, qwen)) and rank(preds[(iid, qwen)]["files"], set(bench[iid]["gt_files"])) is None]

good.sort(key=lambda x: len(bench[x]["issue_title"]))
miss.sort(key=lambda x: len(bench[x]["issue_title"]))

for iid in good[:3]:
    show(iid, "AI RIGHT ON 1ST GUESS")
for iid in miss[:2]:
    show(iid, "AI MISSED")
