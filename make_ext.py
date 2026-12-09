"""Build the extension set: more screened 2025+ defects, to enlarge the fair subset.

Eligible = new-period pool (data/pool_all.jsonl) minus the hand-screening exclusions
(data/excluded.tsv) minus the bugs already in data/eval_new.jsonl minus four pool entries
that were never hand-screened. Per project, bugs are drawn with a fixed seed up to a cap.
Projects whose file list always exceeds the prompt cap get a smaller cap, because those
bugs cannot change the baseline-vs-technique comparison for the prompt-based techniques.

Writes data/eval_ext.jsonl (same format as eval_new.jsonl, plus "set": "extension") and
data/eval_new_plus_ext.jsonl (both sets together, for the extended analysis).
"""
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_sets import enrich  # same derived fields as the main set

SEED = 6141
CAP = {"pytest-dev/pytest": 12, "psf/black": 12, "python-poetry/poetry": 12}
DEFAULT_CAP = 8
NOT_SCREENED = {"pydantic__pydantic-13631", "pydantic__pydantic-12100",
                "pytest-dev__pytest-14724", "pytest-dev__pytest-13896"}


def load(p):
    return [json.loads(l) for l in open(p) if l.strip()]


def main():
    d = Path("data")
    pool = load(d / "pool_all.jsonl")
    excluded = {l.split("\t")[0] for l in open(d / "excluded.tsv") if l.strip()}
    evn = load(d / "eval_new.jsonl")
    in_eval = {i["instance_id"] for i in evn}
    by_repo = defaultdict(list)
    for p in pool:
        iid = p["instance_id"]
        if iid in excluded or iid in in_eval or iid in NOT_SCREENED:
            continue
        if p.get("issue_created_at", "") < "2025-01-01":
            continue
        by_repo[p["repo"]].append(p)
    ext = []
    for repo in sorted(by_repo):
        items = sorted(by_repo[repo], key=lambda x: x["instance_id"])
        random.Random(f"{SEED}-{repo}").shuffle(items)
        for inst in items[:CAP.get(repo, DEFAULT_CAP)]:
            inst = enrich(dict(inst), "2025+", {})
            inst["set"] = "extension"
            ext.append(inst)
    with open(d / "eval_ext.jsonl", "w") as f:
        for i in ext:
            f.write(json.dumps(i) + "\n")
    with open(d / "eval_new_plus_ext.jsonl", "w") as f:
        for i in evn + ext:
            f.write(json.dumps(i) + "\n")
    counts = defaultdict(int)
    for i in ext:
        counts[i["repo"]] += 1
    print("eligible not yet used:", sum(len(v) for v in by_repo.values()))
    print("extension:", dict(counts), "total", len(ext))
    print("wrote data/eval_ext.jsonl and data/eval_new_plus_ext.jsonl", len(evn) + len(ext), "bugs")


if __name__ == "__main__":
    main()
