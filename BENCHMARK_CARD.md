# Benchmark Card: FreshFL-Py (issue-based fault localization, Python)

*Modeled on Datasheets for Datasets (Gebru et al.). One page.*

**Task.** Fault localization from a bug report. Input: the GitHub issue (title + body,
max 6,000 characters) and the list of non-test Python source files at the commit before
the fix. Output: up to 5 ranked files and 5 ranked functions (`path.py::Class.method`).

**Size.** 154 evaluation bugs (2025+) and 32 older bugs (2022-23) for the memorization
check; 10 projects.

| Project | 2025+ bugs | | Project | 2025+ bugs |
|---|---|---|---|---|
| psf/black | 24 | | pydantic/pydantic | 16 |
| pytest-dev/pytest | 24 | | sympy/sympy | 16 |
| python-poetry/poetry | 20 | | matplotlib/matplotlib | 13 |
| pandas-dev/pandas | 16 | | Textualize/rich | 11 |
| scikit-learn/scikit-learn | 10 | | pallets/flask | 4 |

Older set: 32 bugs from rich, black, pydantic and pytest (8 per project).

**Source.** Issue-PR pairs mined from GitHub: merged PRs that link exactly one issue.

**Collection funnel (2025+).** 3,336 merged PRs screened, then the automatic rules (stated
before any model was run): a linked issue that is not a PR, issue opened inside the window,
1-3 non-test source files changed, non-empty body, not a duplicate. 307 passed. Hand
screening removed 84 that were not bugs (features, docs, typing, style, API design, CI,
performance, refactors, questions); every removal and its reason is in `data/excluded.tsv`.
223 eligible, 154 used: 91 sampled first, 63 added from the same pool with a fixed seed.

**Oracle.** Developer ground truth: the non-test `.py` files changed by the merged fix, and
the functions whose lines the fix changed, mapped with Python `ast` at the parent commit.
145 of 154 bugs have a function-level oracle (the others change only module-level code).

**Recency window.** Issues opened between 2025-02 and 2026-10 (mining window 2025-01-01 to
2026-10-31); 98 of 154 are from 2026. Model training cutoffs: gpt-oss-20b mid-2024, Gemma 4
Jan 2025, Nemotron 3.5 Sep 2025 (pre-training), Qwen 3.8 not published.

**Subsets.** *Fair* (101 bugs): the issue does not name a changed file; the primary metric
(Func@1) is reported on this subset. Also tagged: traceback in the issue (14), multi-file
fix (24), project size (small < 75 files: 28, medium: 71, large > 200: 55).

**Contamination checks.** (1) Recency window above. (2) Old (2022-23) vs new bugs on the
same 4 projects: all 4 models scored *lower* on old bugs (File@1, e.g. Gemma 44% vs 53%).
(3) Nemotron, bugs before vs after its cutoff: no pre-cutoff advantage.

**Licences.** MIT: rich, black, pydantic, pytest, poetry. BSD-3-Clause: flask, pandas,
scikit-learn, sympy. Matplotlib License (PSF-based, BSD-compatible): matplotlib. The
benchmark stores issue text, commit IDs and file/function names, not project source code;
code is fetched from the original repositories at the pinned commit.

**Known limitations.**
- Python only; 10 popular, well-documented projects.
- One annotator did the hand screening (no inter-rater statistic).
- The oracle is the developers' fix; another valid fix location counts as wrong.
- Fixes touching more than 3 source files are excluded, so very spread-out bugs are missing.
- 53 of 154 issues name the buggy file; results on all bugs overstate fair performance.
- Uneven project sizes: flask contributes only 4 bugs.

**Reproduction.** `python3 analyze.py --new data/eval_new_plus_ext.jsonl --out results/analysis_ext`
re-creates every table from the cached model answers, with no API keys.
