#!/usr/bin/env python3
"""
Retry only the bugs whose latest run-1 record failed for an infrastructure reason
(server error after retries, or a local git/harness error), not because of the model.
Model failures (truncated output, unparseable answer, over the size cap) are kept as they are.

Usage:  python3 retry_failed.py            # list what would be retried
        python3 retry_failed.py --run      # retry them (cached answers are reused)
"""
import argparse
import json
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

INFRA = ("harness", "gave_up", "api_error")
BENCHES = ["data/eval_new_plus_ext.jsonl", "data/eval_old.jsonl"]


def load(p):
    return [json.loads(l) for l in Path(p).read_text().splitlines() if l.strip()]


def failures(models):
    insts = {}
    for b in BENCHES:
        for i in load(b):
            insts[i["instance_id"]] = (b, i)
    latest = {}
    for r in load("results/runs.jsonl"):
        if r["run"] == 1 and r["model"] in models and r["instance_id"] in insts:
            latest[(r["instance_id"], r["model"], r["technique"])] = r
    todo = defaultdict(list)                       # (bench, model, technique) -> instances
    for (iid, model, tech), r in latest.items():
        if r["prediction"] is None and (r.get("error") or "").startswith(INFRA):
            bench, inst = insts[iid]
            todo[(bench, model, tech)].append(inst)
    return todo


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", action="store_true")
    ap.add_argument("--models", nargs="+", default=["google:gemma-4-31b-it",
                    "nvidia:nvidia/nemotron-3.5-lightning-30b-a3b"])
    A = ap.parse_args()
    todo = failures(A.models)
    total = sum(len(v) for v in todo.values())
    for (bench, model, tech), v in sorted(todo.items()):
        print(f"{len(v):3d}  {model:<46} {tech:<13} {bench}")
    print(f"{total} infrastructure failures")
    if not A.run or not total:
        return
    for k, ((bench, model, tech), v) in enumerate(sorted(todo.items())):
        tmp = Path(f"data/_retry_{k}.jsonl")
        tmp.write_text("".join(json.dumps(i) + "\n" for i in v))
        print(f"\n== retry {len(v)} x {tech} on {model}", flush=True)
        subprocess.run([sys.executable, "-u", "fl_run.py", "--bench", str(tmp), "--models", model,
                        "--techniques", tech, "--runs", "1"])
        tmp.unlink()
    left = sum(len(v) for v in failures(A.models).values())
    print(f"\nDone. Infrastructure failures left: {left} (was {total})")


if __name__ == "__main__":
    main()
