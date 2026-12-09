# LLM Fault Localization on Fresh Python Bugs

SOEN 6141 (AI-Driven Software Improvement and Repair), Prof. Jinqiu Yang, Concordia University, Fall 2026.
Author: Himanshu Banwal.

Given a GitHub bug report and the project's list of source files, an LLM ranks the
**top-5 files and functions** to fix. The answer is checked against the fix the developers
actually merged. This repository contains the benchmark, the code, every model answer
(cached), and the analysis that produces every number in the report.

See `BENCHMARK_CARD.md` for the one-page benchmark card.

## Headline results (154 bugs reported in 2025-2026)

| | Func@1 on fair bugs (primary) | File@1, all bugs |
|---|---|---|
| Gemma 4 31B, baseline | 10% | 34% |
| Gemma 4 31B, Search | 21% | 56% |
| Gemma 4 31B, **Search + Read** | **31%** (+21 pts, Holm p < 0.001) | **63%** |
| Nemotron 3.5 30B-A3B, baseline | 6% | 31% |
| Nemotron 3.5 30B-A3B, Search | 16% | 47% |

*Fair* = the bug report does not name the buggy file (101 of 154 bugs). Full tables:
`results/analysis_ext/tables.md`; every number: `results/analysis_ext/summary.json`.

## The benchmark

| Step | 2025+ bugs | 2022-23 bugs |
|---|---|---|
| Merged PRs screened | 3,336 | 800 |
| Passed automatic rules (linked issue, 1-3 source files changed, ...) | 307 | 124 |
| Removed by hand screening (not a real bug) | -84 | -37 |
| Eligible | 223 | 87 |
| **Used** | **154** (91 sampled + 63 added) | **32** |

- 10 Python projects: rich, matplotlib, flask, pandas, black, pydantic, pytest, poetry,
  scikit-learn, sympy.
- Hand-screening reasons for every excluded fix: `data/excluded.tsv`.
- Oracle: the non-test source files and functions changed by the merged fix, mapped with
  Python `ast` at the commit before the fix.
- The 32 old bugs (same 4 projects) are used only for the memorization check.

## Models and techniques

Four free open-weight models: `gpt-oss-20b` (OpenAI), `qwen3.8-27b` (Alibaba),
`gemma-4-31b-it` (Google), `nemotron-3.5-lightning-30b-a3b` (NVIDIA).

Every technique has the **same budget**: at most 2 calls, at most 3,500 prompt tokens,
4,096 output tokens, temperature 0. Prompts over the cap are recorded as a miss, never cut.

| Technique | What the model gets |
|---|---|
| `baseline` | issue + full file list |
| `search` | issue + 10 files ranked by BM25 + their function names |
| `search_paths` | ablation: same, without the function names |
| `read` | step 2 shows the real functions of the 3 files it picked |
| `check` | step 2 shows up to 40 lines of code of the functions it named |
| `check_nocode` | ablation: step 2 says only whether each function exists |
| `examples` | 2 older solved bugs from the same project |
| `search_read` | `search`, then the `read` step on the files search picked |
| `vote` | Borda vote over the 4 models' baseline answers (no extra calls) |

## Reproduce

Requirements: Python 3.10+, `git`; `pip install -r requirements.txt` (`matplotlib` only for figures).

### 1. Re-create every table from the saved answers (no API keys, about a minute)

```bash
python3 analyze.py --new data/eval_new_plus_ext.jsonl --out results/analysis_ext
python3 find_example.py          # the worked example in the report
```

All model answers are cached in `results/llm_cache/` and `results/runs.jsonl`, so this needs
no network. Add `--no-figures` if matplotlib is not installed. The F6/F7 failure split
(invented vs. existing function) needs the cloned projects from step 2.

### 2. Re-run the experiments

Keys are read **only from environment variables**; never put them in a file.

```bash
export GITHUB_TOKEN=...      # mining only
export GROQ_API_KEY=...      # gpt-oss, Qwen
export GEMINI_API_KEY=...    # Gemma
export NVIDIA_API_KEY=...    # Nemotron

python3 fl_run.py --bench data/eval_new_plus_ext.jsonl --prepare          # clone projects once
python3 -u fl_run.py --bench data/eval_new_plus_ext.jsonl \
    --models google:gemma-4-31b-it nvidia:nvidia/nemotron-3.5-lightning-30b-a3b \
    --techniques baseline search search_paths read check check_nocode examples search_read
python3 -u fl_run.py --bench data/eval_new_plus_ext.jsonl \
    --models groq:openai/gpt-oss-20b groq:qwen/qwen3.8-27b --techniques baseline
python3 -u fl_run.py --bench data/eval_old.jsonl --models <same models> --techniques baseline
```

Every call is cached by (model, run, max tokens, prompt), so a stopped run can simply be
started again. `--shard k/n` splits the bugs over n terminals. Free-tier daily limits apply.

### 3. Rebuild the benchmark from GitHub (optional, hours)

```bash
python3 -u mine_benchmark.py --repos <owner/name ...> --since 2025-01-01 --until 2026-10-31 --out data_new
python3 make_sets.py --new-repos <owner/name ...>   # applies data/excluded.tsv
python3 make_ext.py                                 # the 63-bug extension (seeded)
```

## Repository layout

| Path | Contents |
|---|---|
| `mine_benchmark.py` | mines merged PRs and linked issues, applies the automatic rules |
| `make_sets.py`, `make_ext.py` | hand-screening exclusions, sampling, the extension |
| `fl_run.py` | runs every technique with the shared budget and the cache |
| `fl_baseline.py`, `repo_code.py`, `llm.py` | prompts and parsing, code access, API client |
| `analyze.py` | metrics, bootstrap CIs, paired sign tests, Holm, power, all tables |
| `find_example.py` | picks worked examples for the report |
| `data/` | benchmark files (`eval_new_plus_ext.jsonl`, `eval_old.jsonl`, `excluded.tsv`, ...) |
| `results/runs.jsonl` | one line per bug x model x technique x run |
| `results/llm_cache/` | every raw model response |
| `results/trees/` | project file lists at each bug's commit |
| `results/analysis_ext/` | final tables, `summary.json`, figures |
| `results/cost_log_v2.csv` | cost log: every call with tokens, wall-clock time, attempts, cached or not |
| `logs/` | raw console logs of the runs |
| `BENCHMARK_CARD.md` | one-page benchmark card |

## Licence and data

Code: MIT (see `LICENSE`). Issue texts and fixes come from public GitHub projects and
remain under their own licences; they are included only for research reproducibility.
