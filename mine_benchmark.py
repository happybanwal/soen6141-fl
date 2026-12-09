#!/usr/bin/env python3
"""
Mine a fault-localization benchmark from GitHub issue -> fix-PR pairs.

For each repo:
  1. List merged PRs (merged on/after --since) whose body says "fixes #N" etc.
  2. Keep pairs where the linked issue was also created on/after --since
     (contamination control: postdates the models' training data).
  3. Ground truth = non-test .py source files changed by the fix PR (1..--max-files),
     plus the functions those changes touch, resolved with `ast` at the PR's base commit.
  4. Every dropped candidate is logged with a reason -> funnel for validity docs.

Outputs (in --out dir):
  benchmark.jsonl   one accepted instance per line
  dropped.jsonl     every rejected candidate + reason
  funnel.json       counts per repo and per drop reason

Usage:
  export GITHUB_TOKEN=ghp_xxx
  python mine_benchmark.py --repos encode/httpx Textualize/rich pydantic/pydantic \
      --since 2025-01-01 --max-prs 300 --out data
"""
import argparse
import ast
import base64
import json
import os
import re
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import requests

API = "https://api.github.com"
CLOSING_KW = r"\b(?:close[sd]?|fix(?:e[sd])?|resolve[sd]?)\s*:?\s+"


def closing_refs(body, repo):
    """Issue numbers this PR says it closes: '#N', 'owner/repo#N', or a full issue URL."""
    r = re.escape(repo)
    pat = re.compile(
        CLOSING_KW + rf"(?:#|{r}#|https?://github\.com/{r}/issues/)(\d+)", re.IGNORECASE)
    return sorted({int(n) for n in pat.findall(body)})


# Not "source code": tests, docs, examples, build/config scripts.
TEST_PATH_RE = re.compile(
    r"(^|/)(tests?|testing|docs?|examples?|benchmarks?|scripts?)(/|$)"
    r"|(^|/)test_[^/]*\.py$|_test\.py$|(^|/)(conftest|setup|noxfile|conf)\.py$")
HUNK_RE = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")

SESSION = requests.Session()


class _CliResp:
    def __init__(self, code, text):
        self.status_code, self.text, self.headers = code, text, {}

    def json(self):
        return json.loads(self.text)


def _gh_cli(url, params):
    """GET through the authenticated `gh` CLI (used when GITHUB_TOKEN is not set)."""
    import subprocess
    path = url.replace(API + "/", "")
    cmd = ["gh", "api", "-X", "GET", path]
    for k, v in (params or {}).items():
        cmd += ["-f", f"{k}={v}"]
    for attempt in range(5):
        p = subprocess.run(cmd, capture_output=True, text=True)
        if p.returncode == 0:
            return _CliResp(200, p.stdout)
        m = re.search(r"HTTP (\d{3})", p.stderr)
        code = int(m.group(1)) if m else 599
        if code in (403, 429) and "rate limit" in p.stderr.lower():
            time.sleep(60)
            continue
        if code >= 500:
            time.sleep(2 ** attempt)
            continue
        return _CliResp(code, p.stderr)
    return _CliResp(code, p.stderr)


def gh(url, params=None, accept="application/vnd.github+json"):
    """GET with auth + rate-limit handling."""
    token = os.environ.get("GITHUB_TOKEN")
    if not token and os.environ.get("FL_USE_GH_CLI"):
        return _gh_cli(url, params)
    headers = {"Accept": accept, "X-GitHub-Api-Version": "2022-11-28"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    for attempt in range(5):
        r = SESSION.get(url, params=params, headers=headers, timeout=30)
        if r.status_code in (403, 429) and (
            r.headers.get("X-RateLimit-Remaining") == "0" or "rate limit" in r.text.lower()
        ):
            reset = int(r.headers.get("X-RateLimit-Reset", time.time() + 60))
            wait = max(5, reset - int(time.time()) + 2)
            print(f"  rate limited, sleeping {wait}s", file=sys.stderr)
            time.sleep(min(wait, 900))
            continue
        if r.status_code >= 500:
            time.sleep(2 ** attempt)
            continue
        return r
    return r


def list_merged_prs(repo, since, max_prs):
    """Yield merged PR objects (most recently updated first) merged on/after `since`.
    Uses the repo-scoped pulls endpoint, so no search-API cap or search rate limit."""
    page, seen, stale_pages = 1, 0, 0
    while seen < max_prs:
        r = gh(f"{API}/repos/{repo}/pulls", {"state": "closed", "sort": "updated",
                                             "direction": "desc", "per_page": 100,
                                             "page": page})
        if r.status_code != 200:
            print(f"  listing PRs failed {r.status_code}: {r.text[:200]}", file=sys.stderr)
            return
        prs = r.json()
        if not prs:
            return
        hit = False
        for pr in prs:
            if pr.get("merged_at") and pr["merged_at"][:10] >= since:
                hit = True
                yield pr
                seen += 1
                if seen >= max_prs:
                    return
        # Sorted by update time, so once several pages yield nothing new, stop.
        stale_pages = 0 if hit else stale_pages + 1
        if stale_pages >= 3:
            return
        page += 1


def search_merged_prs(repo, since, until, max_prs):
    """Yield full PR objects merged in [since, until], newest first (search API, max 1000)."""
    q = f"repo:{repo} is:pr is:merged merged:{since}..{until}"
    page, seen = 1, 0
    while seen < max_prs and page <= 10:
        r = gh(f"{API}/search/issues", {"q": q, "per_page": 100, "page": page,
                                        "sort": "created", "order": "desc"})
        if r.status_code != 200:
            print(f"  search failed {r.status_code}: {r.text[:200]}", file=sys.stderr)
            return
        items = r.json().get("items", [])
        if not items:
            return
        for it in items:
            it["merged_at"] = (it.get("pull_request") or {}).get("merged_at")
            yield it  # full PR (base commit) is fetched later, only for linked fixes
            seen += 1
            if seen >= max_prs:
                return
        page += 1
        time.sleep(2)  # search API: 30 requests/minute


TRACEBACK_RE = re.compile(r'Traceback \(most recent call last\)|File "[^"]+", line \d+')


def changed_old_lines(patch):
    """Old-side line numbers touched by a unified diff patch.
    Pure insertions are attributed to the old line just before the insertion."""
    lines = set()
    if not patch:
        return lines
    old_ln = None
    for raw in patch.splitlines():
        m = HUNK_RE.match(raw)
        if m:
            old_ln = int(m.group(1))
            continue
        if old_ln is None:
            continue
        if raw.startswith("-"):
            lines.add(old_ln)
            old_ln += 1
        elif raw.startswith("+"):
            lines.add(max(old_ln - 1, 1))
        else:
            old_ln += 1
    return lines


def function_spans(source):
    """[(qualified_name, start, end)] for every def/async def, classes as prefixes."""
    spans = []

    def walk(node, prefix):
        for child in ast.iter_child_nodes(node):
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                name = f"{prefix}{child.name}"
                spans.append((name, child.lineno, child.end_lineno))
                walk(child, name + ".")
            elif isinstance(child, ast.ClassDef):
                walk(child, f"{prefix}{child.name}.")
            else:
                walk(child, prefix)

    walk(ast.parse(source), "")
    return spans


def enclosing_functions(source, lines):
    """Innermost function containing each changed line; None if module-level."""
    try:
        spans = function_spans(source)
    except SyntaxError:
        return None
    found = set()
    for ln in lines:
        best = None
        for name, s, e in spans:
            if s <= ln <= e and (best is None or (e - s) < (best[2] - best[1])):
                best = (name, s, e)
        if best:
            found.add(best[0])
    return sorted(found)


def file_at(repo, path, sha):
    r = gh(f"{API}/repos/{repo}/contents/{path}", {"ref": sha})
    if r.status_code != 200:
        return None
    data = r.json()
    if data.get("encoding") == "base64":
        return base64.b64decode(data["content"]).decode("utf-8", errors="replace")
    return None


def process_pr(repo, pr, since, max_files, until=None):
    """Return (instance, None) or (None, reason)."""
    num = pr["number"]
    body = pr.get("body") or ""
    issue_nums = closing_refs(body, repo)
    if not issue_nums:
        return None, "no_linked_issue"
    if len(issue_nums) > 1:
        return None, "multiple_linked_issues"
    inum = issue_nums[0]

    issue_r = gh(f"{API}/repos/{repo}/issues/{inum}")
    if issue_r.status_code != 200:
        return None, "issue_not_found"
    issue = issue_r.json()
    if "pull_request" in issue:
        return None, "linked_item_is_pr"
    if issue["created_at"][:10] < since:
        return None, "issue_before_cutoff"
    if until and issue["created_at"][:10] > until:
        return None, "issue_after_window"
    if not (issue.get("body") or "").strip():
        return None, "empty_issue_body"

    files = gh(f"{API}/repos/{repo}/pulls/{num}/files", {"per_page": 100}).json()
    src = [f for f in files
           if f["filename"].endswith(".py") and not TEST_PATH_RE.search(f["filename"])
           and f["status"] in ("modified", "renamed")]
    if not src:
        return None, "no_src_py_changes"
    if len(src) > max_files:
        return None, "too_many_src_files"

    if "base" not in pr:  # came from search: fetch the full PR for its base commit
        full = gh(f"{API}/repos/{repo}/pulls/{num}")
        if full.status_code != 200:
            return None, "pr_not_found"
        pr = full.json()
    base_sha = pr["base"]["sha"]
    gt_files, gt_funcs = [], []
    for f in src:
        old_path = f.get("previous_filename", f["filename"])
        source = file_at(repo, old_path, base_sha)
        if source is None:
            return None, "base_file_unavailable"
        funcs = enclosing_functions(source, changed_old_lines(f.get("patch")))
        if funcs is None:
            return None, "unparseable_source"
        gt_files.append(old_path)
        gt_funcs.extend(f"{old_path}::{fn}" for fn in funcs)

    issue_text = f"{issue['title']}\n{issue.get('body') or ''}"
    leaks = [p for p in gt_files if p in issue_text or Path(p).name in issue_text]

    return {
        "instance_id": f"{repo.replace('/', '__')}-{inum}",
        "repo": repo,
        "issue_number": inum,
        "issue_title": issue["title"],
        "issue_body": issue.get("body") or "",
        "issue_created_at": issue["created_at"],
        "fix_pr": num,
        "fix_pr_merged_at": pr.get("merged_at"),
        "base_commit": base_sha,
        "gt_files": gt_files,
        "gt_functions": sorted(set(gt_funcs)),
        "module_level_change": len(gt_funcs) == 0,
        "file_named_in_issue": leaks,
        "has_traceback": bool(TRACEBACK_RE.search(issue_text)),
        "fix_lines_changed": sum(f.get("additions", 0) + f.get("deletions", 0) for f in src),
        "n_gt_files": len(gt_files),
    }, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repos", nargs="+", required=True)
    ap.add_argument("--since", default="2025-01-01")
    ap.add_argument("--until", default=None,
                    help="last merge/issue date (YYYY-MM-DD); pins the dataset window")
    ap.add_argument("--max-prs", type=int, default=300, help="PRs to scan per repo")
    ap.add_argument("--max-files", type=int, default=3)
    ap.add_argument("--out", default="data")
    args = ap.parse_args()

    if not os.environ.get("GITHUB_TOKEN") and not os.environ.get("FL_USE_GH_CLI"):
        print("WARNING: GITHUB_TOKEN not set; you will hit rate limits fast.", file=sys.stderr)

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    funnel = defaultdict(Counter)
    seen_issues = set()

    with open(out / "benchmark.jsonl", "w") as fb, open(out / "dropped.jsonl", "w") as fd:
        for repo in args.repos:
            print(f"== {repo}")
            prs = (search_merged_prs(repo, args.since, args.until, args.max_prs) if args.until
                   else list_merged_prs(repo, args.since, args.max_prs))
            for pr in prs:
                num = pr["number"]
                funnel[repo]["prs_screened"] += 1
                try:
                    inst, reason = process_pr(repo, pr, args.since, args.max_files, args.until)
                except Exception as e:  # keep mining; record the failure
                    inst, reason = None, f"error:{type(e).__name__}"
                if inst and (repo, inst["issue_number"]) in seen_issues:
                    inst, reason = None, "duplicate_issue"
                if inst:
                    seen_issues.add((repo, inst["issue_number"]))
                    funnel[repo]["accepted"] += 1
                    fb.write(json.dumps(inst) + "\n")
                    fb.flush()
                    print(f"  + PR #{num} -> issue #{inst['issue_number']} "
                          f"{inst['gt_files']}")
                else:
                    funnel[repo][f"drop:{reason}"] += 1
                    fd.write(json.dumps({"repo": repo, "pr": num, "reason": reason}) + "\n")

    summary = {"since": args.since, "until": args.until, "max_files": args.max_files,
               "per_repo": {r: dict(c) for r, c in funnel.items()}}
    (out / "funnel.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
