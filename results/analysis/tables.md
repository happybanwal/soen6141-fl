
### Main results, 2025+ bugs (run 1)

| Model | Technique | n | Valid | File@1 | File@5 | All files@5 | File MRR | Func@1 | PRIMARY: Func@1, fair subset [95% CI] |
|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b-it | Baseline | 91 | 54% | 40% | 45% | 41% | 0.42 | 21% | 10% [3%–19%] |
| gemma-4-31b-it | Search (A) | 91 | 69% | 58% | 60% | 53% | 0.59 | 32% | 16% [7%–26%] |
| gemma-4-31b-it | Search, paths only (abl.) | 91 | 70% | 47% | 55% | 47% | 0.50 | 25% | 9% [2%–17%] |
| gemma-4-31b-it | Read (A/D) | 91 | 51% | 40% | 41% | 37% | 0.40 | 30% | 21% [12%–33%] |
| gemma-4-31b-it | Check (B) | 91 | 52% | 37% | 42% | 38% | 0.39 | 20% | 10% [3%–19%] |
| gemma-4-31b-it | Check, no code (abl.) | 91 | 53% | 38% | 43% | 40% | 0.40 | 20% | 9% [2%–17%] |
| gemma-4-31b-it | Examples (E) | 91 | 62% | 47% | 48% | 44% | 0.48 | 26% | 19% [10%–29%] |
| gpt-oss-20b | Baseline | 91 | 54% | 34% | 40% | 33% | 0.37 | 17% | 7% [2%–14%] |
| qwen3.8-27b | Baseline | 91 | 71% | 54% | 62% | 56% | 0.57 | 23% | 14% [5%–22%] |
| nemotron-3.5-lightning-30b-a3b | Baseline | 91 | 47% | 33% | 37% | 34% | 0.35 | 15% | 5% [0%–12%] |
| nemotron-3.5-lightning-30b-a3b | Search (A) | 91 | 58% | 51% | 51% | 45% | 0.51 | 33% | 17% [9%–28%] |
| nemotron-3.5-lightning-30b-a3b | Search, paths only (abl.) | 91 | 70% | 55% | 60% | 53% | 0.58 | 31% | 12% [5%–21%] |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | 91 | 47% | 35% | 37% | 33% | 0.36 | 24% | 17% [9%–28%] |
| nemotron-3.5-lightning-30b-a3b | Check (B) | 91 | 47% | 32% | 36% | 33% | 0.34 | 17% | 9% [3%–16%] |
| nemotron-3.5-lightning-30b-a3b | Check, no code (abl.) | 91 | 47% | 34% | 37% | 34% | 0.36 | 15% | 5% [0%–12%] |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | 91 | 46% | 37% | 38% | 35% | 0.38 | 16% | 7% [2%–14%] |
| vote(all models) | Vote (C) | 91 | 71% | 53% | 64% | 58% | 0.58 | 25% | 16% [7%–26%] |

### Paired comparison with the baseline (primary metric, same bugs): fixed / broken / sign-test p

| Model | Technique | Fixed | Broken | p |
|---|---|---|---|---|
| gemma-4-31b-it | Check (B) | 3 | 3 | 1.000 |
| gemma-4-31b-it | Check, no code (abl.) | 0 | 1 | 1.000 |
| gemma-4-31b-it | Examples (E) | 6 | 1 | 0.125 |
| gemma-4-31b-it | Read (A/D) | 8 | 2 | 0.109 |
| gemma-4-31b-it | Search (A) | 7 | 4 | 0.549 |
| gemma-4-31b-it | Search, paths only (abl.) | 2 | 3 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | 2 | 0 | 0.500 |
| nemotron-3.5-lightning-30b-a3b | Check, no code (abl.) | 0 | 0 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | 2 | 1 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | 7 | 0 | 0.016 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | 8 | 1 | 0.039 |
| nemotron-3.5-lightning-30b-a3b | Search, paths only (abl.) | 5 | 1 | 0.219 |

### Paired tests against the baseline: difference with 95% CI, sign-test p and Holm-adjusted p

| Model | Technique | Metric and subset | Bugs | Fixed | Broken | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|---|---|---|---|---|
| gemma-4-31b-it | Search (A) | File@1, all 91 bugs | 91 | 27 | 10 | +19 pts [+5, +31] | 0.008 | 0.046 |
| gemma-4-31b-it | Search, paths only (abl.) | File@1, all 91 bugs | 91 | 15 | 8 | +8 pts [-2, +18] | 0.210 | 0.840 |
| gemma-4-31b-it | Read (A/D) | File@1, all 91 bugs | 91 | 2 | 2 | +0 pts [-4, +4] | 1.000 | 1.000 |
| gemma-4-31b-it | Check (B) | File@1, all 91 bugs | 91 | 2 | 4 | -2 pts [-8, +3] | 0.688 | 1.000 |
| gemma-4-31b-it | Check, no code (abl.) | File@1, all 91 bugs | 91 | 0 | 1 | -1 pts [-3, +0] | 1.000 | 1.000 |
| gemma-4-31b-it | Examples (E) | File@1, all 91 bugs | 91 | 9 | 2 | +8 pts [+1, +14] | 0.065 | 0.327 |
| gemma-4-31b-it | Search (A) | Func@1, fair bugs (primary) | 58 | 7 | 4 | +5 pts [-5, +16] | 0.549 | 1.000 |
| gemma-4-31b-it | Search, paths only (abl.) | Func@1, fair bugs (primary) | 58 | 2 | 3 | -2 pts [-9, +5] | 1.000 | 1.000 |
| gemma-4-31b-it | Read (A/D) | Func@1, fair bugs (primary) | 58 | 8 | 2 | +10 pts [+0, +22] | 0.109 | 0.656 |
| gemma-4-31b-it | Check (B) | Func@1, fair bugs (primary) | 58 | 3 | 3 | +0 pts [-9, +9] | 1.000 | 1.000 |
| gemma-4-31b-it | Check, no code (abl.) | Func@1, fair bugs (primary) | 58 | 0 | 1 | -2 pts [-5, +0] | 1.000 | 1.000 |
| gemma-4-31b-it | Examples (E) | Func@1, fair bugs (primary) | 58 | 6 | 1 | +9 pts [+0, +17] | 0.125 | 0.656 |
| gemma-4-31b-it | Search (A) | File@1, projects > 200 files | 32 | 15 | 1 | +44 pts [+25, +62] | 0.001 | 0.003 |
| gemma-4-31b-it | Search, paths only (abl.) | File@1, projects > 200 files | 32 | 12 | 2 | +31 pts [+9, +50] | 0.013 | 0.065 |
| gemma-4-31b-it | Read (A/D) | File@1, projects > 200 files | 32 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |
| gemma-4-31b-it | Check (B) | File@1, projects > 200 files | 32 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |
| gemma-4-31b-it | Check, no code (abl.) | File@1, projects > 200 files | 32 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |
| gemma-4-31b-it | Examples (E) | File@1, projects > 200 files | 32 | 1 | 0 | +3 pts [+0, +9] | 1.000 | 1.000 |
| gemma-4-31b-it | Search (A) | Func@1, projects > 200 files | 29 | 9 | 0 | +31 pts [+14, +48] | 0.004 | 0.023 |
| gemma-4-31b-it | Search, paths only (abl.) | Func@1, projects > 200 files | 29 | 6 | 0 | +21 pts [+7, +38] | 0.031 | 0.156 |
| gemma-4-31b-it | Read (A/D) | Func@1, projects > 200 files | 29 | 2 | 0 | +7 pts [+0, +17] | 0.500 | 1.000 |
| gemma-4-31b-it | Check (B) | Func@1, projects > 200 files | 29 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |
| gemma-4-31b-it | Check, no code (abl.) | Func@1, projects > 200 files | 29 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |
| gemma-4-31b-it | Examples (E) | Func@1, projects > 200 files | 29 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | File@1, all 91 bugs | 91 | 24 | 8 | +18 pts [+5, +30] | 0.007 | 0.035 |
| nemotron-3.5-lightning-30b-a3b | Search, paths only (abl.) | File@1, all 91 bugs | 91 | 28 | 8 | +22 pts [+10, +34] | 0.001 | 0.007 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | File@1, all 91 bugs | 91 | 2 | 0 | +2 pts [+0, +5] | 0.500 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | File@1, all 91 bugs | 91 | 1 | 2 | -1 pts [-4, +2] | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Check, no code (abl.) | File@1, all 91 bugs | 91 | 1 | 0 | +1 pts [+0, +3] | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | File@1, all 91 bugs | 91 | 9 | 5 | +4 pts [-3, +12] | 0.424 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | Func@1, fair bugs (primary) | 58 | 8 | 1 | +12 pts [+3, +22] | 0.039 | 0.195 |
| nemotron-3.5-lightning-30b-a3b | Search, paths only (abl.) | Func@1, fair bugs (primary) | 58 | 5 | 1 | +7 pts [-2, +16] | 0.219 | 0.875 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | Func@1, fair bugs (primary) | 58 | 7 | 0 | +12 pts [+5, +21] | 0.016 | 0.094 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | Func@1, fair bugs (primary) | 58 | 2 | 0 | +3 pts [+0, +9] | 0.500 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Check, no code (abl.) | Func@1, fair bugs (primary) | 58 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | Func@1, fair bugs (primary) | 58 | 2 | 1 | +2 pts [-3, +9] | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | File@1, projects > 200 files | 32 | 15 | 3 | +38 pts [+12, +59] | 0.008 | 0.038 |
| nemotron-3.5-lightning-30b-a3b | Search, paths only (abl.) | File@1, projects > 200 files | 32 | 16 | 1 | +47 pts [+25, +66] | 0.000 | 0.002 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | File@1, projects > 200 files | 32 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | File@1, projects > 200 files | 32 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Check, no code (abl.) | File@1, projects > 200 files | 32 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | File@1, projects > 200 files | 32 | 0 | 1 | -3 pts [-9, +0] | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | Func@1, projects > 200 files | 29 | 11 | 0 | +38 pts [+21, +55] | 0.001 | 0.006 |
| nemotron-3.5-lightning-30b-a3b | Search, paths only (abl.) | Func@1, projects > 200 files | 29 | 11 | 0 | +38 pts [+21, +55] | 0.001 | 0.006 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | Func@1, projects > 200 files | 29 | 2 | 0 | +7 pts [+0, +17] | 0.500 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | Func@1, projects > 200 files | 29 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Check, no code (abl.) | Func@1, projects > 200 files | 29 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | Func@1, projects > 200 files | 29 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |

### Sample size needed for the primary-metric gain to reach p < 0.05 (80% power, approximate)

| Model | Technique | Changed bugs needed | Fair bugs needed |
|---|---|---|---|
| gemma-4-31b-it | Search (A) | 104 | 544 |
| gemma-4-31b-it | Read (A/D) | 20 | 112 |
| gemma-4-31b-it | Examples (E) | 13 | 106 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | 11 | 66 |
| nemotron-3.5-lightning-30b-a3b | Search, paths only (abl.) | 16 | 146 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | 4 | 32 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | 4 | 112 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | 69 | 1318 |

### By whether the report names the buggy file (2025+)

| Model | Technique | Group | n | Valid | File@1 | Func@1 |
|---|---|---|---|---|---|---|
| gemma-4-31b-it | Baseline | names the file | 32 | 44% | 44% | 41% |
| gemma-4-31b-it | Baseline | does not (fair) | 59 | 59% | 37% | 10% |
| gemma-4-31b-it | Search (A) | names the file | 32 | 84% | 84% | 66% |
| gemma-4-31b-it | Search (A) | does not (fair) | 59 | 61% | 44% | 16% |
| gpt-oss-20b | Baseline | names the file | 32 | 47% | 44% | 38% |
| gpt-oss-20b | Baseline | does not (fair) | 59 | 58% | 29% | 7% |
| qwen3.8-27b | Baseline | names the file | 32 | 53% | 53% | 41% |
| qwen3.8-27b | Baseline | does not (fair) | 59 | 81% | 54% | 14% |
| nemotron-3.5-lightning-30b-a3b | Baseline | names the file | 32 | 44% | 44% | 34% |
| nemotron-3.5-lightning-30b-a3b | Baseline | does not (fair) | 59 | 49% | 27% | 5% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | names the file | 32 | 81% | 81% | 66% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | does not (fair) | 59 | 46% | 34% | 17% |

### By error message (traceback) in the report (2025+)

| Model | Technique | Group | n | Valid | File@1 | Func@1 |
|---|---|---|---|---|---|---|
| gemma-4-31b-it | Baseline | has traceback | 13 | 31% | 23% | 10% |
| gemma-4-31b-it | Baseline | no traceback | 78 | 58% | 42% | 22% |
| gemma-4-31b-it | Search (A) | has traceback | 13 | 77% | 69% | 50% |
| gemma-4-31b-it | Search (A) | no traceback | 78 | 68% | 56% | 30% |
| gpt-oss-20b | Baseline | has traceback | 13 | 46% | 38% | 10% |
| gpt-oss-20b | Baseline | no traceback | 78 | 55% | 33% | 18% |
| qwen3.8-27b | Baseline | has traceback | 13 | 62% | 46% | 10% |
| qwen3.8-27b | Baseline | no traceback | 78 | 73% | 55% | 25% |
| nemotron-3.5-lightning-30b-a3b | Baseline | has traceback | 13 | 38% | 31% | 10% |
| nemotron-3.5-lightning-30b-a3b | Baseline | no traceback | 78 | 49% | 33% | 16% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | has traceback | 13 | 62% | 54% | 40% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | no traceback | 78 | 58% | 50% | 32% |

### By number of files the fix changed (2025+)

| Model | Technique | Group | n | Valid | File@1 | Func@1 |
|---|---|---|---|---|---|---|
| gemma-4-31b-it | Baseline | 1 file | 78 | 53% | 38% | 20% |
| gemma-4-31b-it | Baseline | 2-3 files | 13 | 62% | 46% | 23% |
| gemma-4-31b-it | Search (A) | 1 file | 78 | 71% | 58% | 34% |
| gemma-4-31b-it | Search (A) | 2-3 files | 13 | 62% | 62% | 23% |
| gpt-oss-20b | Baseline | 1 file | 78 | 51% | 31% | 18% |
| gpt-oss-20b | Baseline | 2-3 files | 13 | 69% | 54% | 15% |
| qwen3.8-27b | Baseline | 1 file | 78 | 69% | 49% | 24% |
| qwen3.8-27b | Baseline | 2-3 files | 13 | 85% | 85% | 15% |
| nemotron-3.5-lightning-30b-a3b | Baseline | 1 file | 78 | 47% | 35% | 16% |
| nemotron-3.5-lightning-30b-a3b | Baseline | 2-3 files | 13 | 46% | 23% | 8% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | 1 file | 78 | 60% | 53% | 36% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | 2-3 files | 13 | 46% | 38% | 15% |

### By project size: source files at the bug's commit (2025+)

| Model | Technique | Group | n | Valid | File@1 | Func@1 |
|---|---|---|---|---|---|---|
| gemma-4-31b-it | Baseline | small (<75) | 16 | 50% | 31% | 19% |
| gemma-4-31b-it | Baseline | medium (75-200) | 43 | 77% | 58% | 33% |
| gemma-4-31b-it | Baseline | large (>200) | 32 | 25% | 19% | 3% |
| gemma-4-31b-it | Search (A) | small (<75) | 16 | 75% | 56% | 38% |
| gemma-4-31b-it | Search (A) | medium (75-200) | 43 | 63% | 56% | 29% |
| gemma-4-31b-it | Search (A) | large (>200) | 32 | 75% | 62% | 34% |
| gpt-oss-20b | Baseline | small (<75) | 16 | 75% | 50% | 25% |
| gpt-oss-20b | Baseline | medium (75-200) | 43 | 70% | 44% | 26% |
| gpt-oss-20b | Baseline | large (>200) | 32 | 22% | 12% | 0% |
| qwen3.8-27b | Baseline | small (<75) | 16 | 100% | 62% | 25% |
| qwen3.8-27b | Baseline | medium (75-200) | 43 | 93% | 74% | 36% |
| qwen3.8-27b | Baseline | large (>200) | 32 | 28% | 22% | 3% |
| nemotron-3.5-lightning-30b-a3b | Baseline | small (<75) | 16 | 62% | 19% | 12% |
| nemotron-3.5-lightning-30b-a3b | Baseline | medium (75-200) | 43 | 63% | 49% | 24% |
| nemotron-3.5-lightning-30b-a3b | Baseline | large (>200) | 32 | 19% | 19% | 3% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | small (<75) | 16 | 31% | 19% | 19% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | medium (75-200) | 43 | 70% | 58% | 33% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | large (>200) | 32 | 56% | 56% | 41% |

### Memorization check: old (2022-23) vs new (2025+) bugs, same 4 projects

| Model | Technique | Group | n | Valid | File@1 | Func@1 |
|---|---|---|---|---|---|---|
| gemma-4-31b-it | Baseline | 2022-23 | 32 | 59% | 44% | 7% |
| gemma-4-31b-it | Baseline | 2025+ (same 4 projects) | 47 | 77% | 60% | 35% |
| gemma-4-31b-it | Search (A) | 2025+ (same 4 projects) | 47 | 66% | 57% | 33% |
| gpt-oss-20b | Baseline | 2022-23 | 32 | 69% | 38% | 7% |
| gpt-oss-20b | Baseline | 2025+ (same 4 projects) | 47 | 77% | 53% | 28% |
| qwen3.8-27b | Baseline | 2022-23 | 32 | 100% | 69% | 18% |
| qwen3.8-27b | Baseline | 2025+ (same 4 projects) | 47 | 100% | 79% | 37% |
| nemotron-3.5-lightning-30b-a3b | Baseline | 2022-23 | 32 | 66% | 38% | 11% |
| nemotron-3.5-lightning-30b-a3b | Baseline | 2025+ (same 4 projects) | 47 | 70% | 49% | 26% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | 2025+ (same 4 projects) | 47 | 60% | 49% | 33% |

### By when the bug was reported (2025+); Nemotron 3.5 pre-training cutoff = Sep 2025

| Model | Technique | Group | n | Valid | File@1 | Func@1 |
|---|---|---|---|---|---|---|
| gemma-4-31b-it | Baseline | Feb-Aug 2025 | 17 | 47% | 24% | 6% |
| gemma-4-31b-it | Baseline | Sep-Dec 2025 | 17 | 65% | 53% | 25% |
| gemma-4-31b-it | Baseline | 2026 | 57 | 53% | 40% | 24% |
| gemma-4-31b-it | Search (A) | Feb-Aug 2025 | 17 | 59% | 41% | 24% |
| gemma-4-31b-it | Search (A) | Sep-Dec 2025 | 17 | 47% | 47% | 6% |
| gemma-4-31b-it | Search (A) | 2026 | 57 | 79% | 67% | 43% |
| gpt-oss-20b | Baseline | Feb-Aug 2025 | 17 | 53% | 35% | 6% |
| gpt-oss-20b | Baseline | Sep-Dec 2025 | 17 | 65% | 35% | 19% |
| gpt-oss-20b | Baseline | 2026 | 57 | 51% | 33% | 20% |
| qwen3.8-27b | Baseline | Feb-Aug 2025 | 17 | 94% | 47% | 18% |
| qwen3.8-27b | Baseline | Sep-Dec 2025 | 17 | 88% | 71% | 19% |
| qwen3.8-27b | Baseline | 2026 | 57 | 60% | 51% | 26% |
| nemotron-3.5-lightning-30b-a3b | Baseline | Feb-Aug 2025 | 17 | 53% | 18% | 0% |
| nemotron-3.5-lightning-30b-a3b | Baseline | Sep-Dec 2025 | 17 | 59% | 53% | 19% |
| nemotron-3.5-lightning-30b-a3b | Baseline | 2026 | 57 | 42% | 32% | 19% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | Feb-Aug 2025 | 17 | 35% | 35% | 24% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | Sep-Dec 2025 | 17 | 53% | 47% | 19% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | 2026 | 57 | 67% | 56% | 41% |

### By project (2025+)

| Model | Technique | Group | n | Valid | File@1 | Func@1 |
|---|---|---|---|---|---|---|
| gemma-4-31b-it | Baseline | Textualize/rich | 11 | 73% | 64% | 45% |
| gemma-4-31b-it | Baseline | matplotlib/matplotlib | 8 | 50% | 50% | 0% |
| gemma-4-31b-it | Baseline | pallets/flask | 4 | 25% | 25% | 25% |
| gemma-4-31b-it | Baseline | pandas-dev/pandas | 8 | 50% | 25% | 12% |
| gemma-4-31b-it | Baseline | psf/black | 12 | 58% | 33% | 17% |
| gemma-4-31b-it | Baseline | pydantic/pydantic | 12 | 100% | 92% | 42% |
| gemma-4-31b-it | Baseline | pytest-dev/pytest | 12 | 75% | 50% | 36% |
| gemma-4-31b-it | Baseline | python-poetry/poetry | 8 | 50% | 12% | 0% |
| gemma-4-31b-it | Baseline | scikit-learn/scikit-learn | 8 | 0% | 0% | 0% |
| gemma-4-31b-it | Baseline | sympy/sympy | 8 | 0% | 0% | 0% |
| gemma-4-31b-it | Search (A) | Textualize/rich | 11 | 18% | 18% | 9% |
| gemma-4-31b-it | Search (A) | matplotlib/matplotlib | 8 | 38% | 38% | 0% |
| gemma-4-31b-it | Search (A) | pallets/flask | 4 | 75% | 75% | 75% |
| gemma-4-31b-it | Search (A) | pandas-dev/pandas | 8 | 88% | 88% | 62% |
| gemma-4-31b-it | Search (A) | psf/black | 12 | 75% | 50% | 25% |
| gemma-4-31b-it | Search (A) | pydantic/pydantic | 12 | 83% | 83% | 42% |
| gemma-4-31b-it | Search (A) | pytest-dev/pytest | 12 | 83% | 75% | 55% |
| gemma-4-31b-it | Search (A) | python-poetry/poetry | 8 | 62% | 38% | 0% |
| gemma-4-31b-it | Search (A) | scikit-learn/scikit-learn | 8 | 100% | 88% | 67% |
| gemma-4-31b-it | Search (A) | sympy/sympy | 8 | 75% | 38% | 12% |
| gpt-oss-20b | Baseline | Textualize/rich | 11 | 73% | 55% | 18% |
| gpt-oss-20b | Baseline | matplotlib/matplotlib | 8 | 62% | 50% | 0% |
| gpt-oss-20b | Baseline | pallets/flask | 4 | 75% | 50% | 50% |
| gpt-oss-20b | Baseline | pandas-dev/pandas | 8 | 25% | 0% | 0% |
| gpt-oss-20b | Baseline | psf/black | 12 | 75% | 50% | 17% |
| gpt-oss-20b | Baseline | pydantic/pydantic | 12 | 83% | 50% | 33% |
| gpt-oss-20b | Baseline | pytest-dev/pytest | 12 | 75% | 58% | 45% |
| gpt-oss-20b | Baseline | python-poetry/poetry | 8 | 38% | 0% | 0% |
| gpt-oss-20b | Baseline | scikit-learn/scikit-learn | 8 | 0% | 0% | 0% |
| gpt-oss-20b | Baseline | sympy/sympy | 8 | 0% | 0% | 0% |
| qwen3.8-27b | Baseline | Textualize/rich | 11 | 100% | 82% | 36% |
| qwen3.8-27b | Baseline | matplotlib/matplotlib | 8 | 62% | 62% | 0% |
| qwen3.8-27b | Baseline | pallets/flask | 4 | 100% | 75% | 50% |
| qwen3.8-27b | Baseline | pandas-dev/pandas | 8 | 50% | 25% | 12% |
| qwen3.8-27b | Baseline | psf/black | 12 | 100% | 58% | 17% |
| qwen3.8-27b | Baseline | pydantic/pydantic | 12 | 100% | 100% | 50% |
| qwen3.8-27b | Baseline | pytest-dev/pytest | 12 | 100% | 75% | 45% |
| qwen3.8-27b | Baseline | python-poetry/poetry | 8 | 62% | 25% | 0% |
| qwen3.8-27b | Baseline | scikit-learn/scikit-learn | 8 | 0% | 0% | 0% |
| qwen3.8-27b | Baseline | sympy/sympy | 8 | 0% | 0% | 0% |
| nemotron-3.5-lightning-30b-a3b | Baseline | Textualize/rich | 11 | 82% | 64% | 27% |
| nemotron-3.5-lightning-30b-a3b | Baseline | matplotlib/matplotlib | 8 | 50% | 50% | 0% |
| nemotron-3.5-lightning-30b-a3b | Baseline | pallets/flask | 4 | 25% | 0% | 0% |
| nemotron-3.5-lightning-30b-a3b | Baseline | pandas-dev/pandas | 8 | 25% | 25% | 12% |
| nemotron-3.5-lightning-30b-a3b | Baseline | psf/black | 12 | 75% | 25% | 17% |
| nemotron-3.5-lightning-30b-a3b | Baseline | pydantic/pydantic | 12 | 58% | 58% | 33% |
| nemotron-3.5-lightning-30b-a3b | Baseline | pytest-dev/pytest | 12 | 67% | 50% | 27% |
| nemotron-3.5-lightning-30b-a3b | Baseline | python-poetry/poetry | 8 | 38% | 12% | 0% |
| nemotron-3.5-lightning-30b-a3b | Baseline | scikit-learn/scikit-learn | 8 | 0% | 0% | 0% |
| nemotron-3.5-lightning-30b-a3b | Baseline | sympy/sympy | 8 | 0% | 0% | 0% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | Textualize/rich | 11 | 73% | 55% | 36% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | matplotlib/matplotlib | 8 | 50% | 50% | 43% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | pallets/flask | 4 | 25% | 25% | 25% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | pandas-dev/pandas | 8 | 62% | 62% | 62% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | psf/black | 12 | 33% | 17% | 17% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | pydantic/pydantic | 12 | 67% | 67% | 33% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | pytest-dev/pytest | 12 | 67% | 58% | 45% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | python-poetry/poetry | 8 | 75% | 50% | 12% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | scikit-learn/scikit-learn | 8 | 88% | 88% | 50% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | sympy/sympy | 8 | 25% | 25% | 12% |

### Run-to-run variation at temperature 0 (runs 1-3)

| Model | Technique | Bugs | Identical answers | File@1 per run | Std. dev. |
|---|---|---|---|---|---|
| gemma-4-31b-it | Baseline | 91 | 99% | 40% / 40% / 40% | 0.0 pts |
| qwen3.8-27b | Baseline | 91 | 90% | 54% / 54% / 54% | 0.0 pts |

### Ablations (primary metric)

| Model | Component removed / added | Without | With | Effect |
|---|---|---|---|---|
| gemma-4-31b-it | function lists in Search | 9% | 16% | +7 pts |
| gemma-4-31b-it | showing code in Check | 9% | 10% | +2 pts |
| gemma-4-31b-it | second step of Read (seeing function lists) | 7% | 21% | +14 pts |
| nemotron-3.5-lightning-30b-a3b | function lists in Search | 12% | 17% | +5 pts |
| nemotron-3.5-lightning-30b-a3b | showing code in Check | 5% | 9% | +3 pts |
| nemotron-3.5-lightning-30b-a3b | second step of Read (seeing function lists) | 5% | 17% | +12 pts |

### Failure classification (2025+ bugs, run 1): one cause per bug

| Model | Technique | Cause | Bugs |
|---|---|---|---|
| gemma-4-31b-it | Baseline | F0 cannot run: prompt over the size cap | 26 |
| gemma-4-31b-it | Baseline | F1 no answer: reasoning ran out of tokens | 16 |
| gemma-4-31b-it | Baseline | F3 wrong file: right package, wrong module | 6 |
| gemma-4-31b-it | Baseline | F4 wrong file: wrong part of the codebase | 2 |
| gemma-4-31b-it | Baseline | F5 right file, but no function named in it | 2 |
| gemma-4-31b-it | Baseline | F6 right file, function names invented | 12 |
| gemma-4-31b-it | Baseline | F7 right file, wrong (existing) function | 5 |
| gemma-4-31b-it | Baseline | F8 partial: found only some of the changed files | 3 |
| gemma-4-31b-it | Baseline | OK success | 19 |
| gemma-4-31b-it | Check (B) | F0 cannot run: prompt over the size cap | 26 |
| gemma-4-31b-it | Check (B) | F1 no answer: empty or unparseable output | 2 |
| gemma-4-31b-it | Check (B) | F1 no answer: reasoning ran out of tokens | 16 |
| gemma-4-31b-it | Check (B) | F2 wrong file: every named path is invented | 1 |
| gemma-4-31b-it | Check (B) | F3 wrong file: right package, wrong module | 6 |
| gemma-4-31b-it | Check (B) | F4 wrong file: wrong part of the codebase | 2 |
| gemma-4-31b-it | Check (B) | F5 right file, but no function named in it | 4 |
| gemma-4-31b-it | Check (B) | F6 right file, function names invented | 8 |
| gemma-4-31b-it | Check (B) | F7 right file, wrong (existing) function | 6 |
| gemma-4-31b-it | Check (B) | F8 partial: found only some of the changed files | 2 |
| gemma-4-31b-it | Check (B) | OK success | 18 |
| gemma-4-31b-it | Examples (E) | F0 cannot run: prompt over the size cap | 26 |
| gemma-4-31b-it | Examples (E) | F1 no answer: reasoning ran out of tokens | 9 |
| gemma-4-31b-it | Examples (E) | F3 wrong file: right package, wrong module | 8 |
| gemma-4-31b-it | Examples (E) | F4 wrong file: wrong part of the codebase | 4 |
| gemma-4-31b-it | Examples (E) | F6 right file, function names invented | 10 |
| gemma-4-31b-it | Examples (E) | F7 right file, wrong (existing) function | 8 |
| gemma-4-31b-it | Examples (E) | F8 partial: found only some of the changed files | 2 |
| gemma-4-31b-it | Examples (E) | OK success | 24 |
| gemma-4-31b-it | Read (A/D) | F0 cannot run: prompt over the size cap | 26 |
| gemma-4-31b-it | Read (A/D) | F1 no answer: empty or unparseable output | 3 |
| gemma-4-31b-it | Read (A/D) | F1 no answer: reasoning ran out of tokens | 16 |
| gemma-4-31b-it | Read (A/D) | F3 wrong file: right package, wrong module | 6 |
| gemma-4-31b-it | Read (A/D) | F4 wrong file: wrong part of the codebase | 3 |
| gemma-4-31b-it | Read (A/D) | F5 right file, but no function named in it | 2 |
| gemma-4-31b-it | Read (A/D) | F6 right file, function names invented | 2 |
| gemma-4-31b-it | Read (A/D) | F7 right file, wrong (existing) function | 4 |
| gemma-4-31b-it | Read (A/D) | F8 partial: found only some of the changed files | 3 |
| gemma-4-31b-it | Read (A/D) | OK success | 26 |
| gemma-4-31b-it | Search (A) | F1 no answer: empty or unparseable output | 13 |
| gemma-4-31b-it | Search (A) | F1 no answer: reasoning ran out of tokens | 15 |
| gemma-4-31b-it | Search (A) | F2 wrong file: every named path is invented | 1 |
| gemma-4-31b-it | Search (A) | F3 wrong file: right package, wrong module | 2 |
| gemma-4-31b-it | Search (A) | F4 wrong file: wrong part of the codebase | 5 |
| gemma-4-31b-it | Search (A) | F5 right file, but no function named in it | 2 |
| gemma-4-31b-it | Search (A) | F6 right file, function names invented | 4 |
| gemma-4-31b-it | Search (A) | F7 right file, wrong (existing) function | 12 |
| gemma-4-31b-it | Search (A) | F8 partial: found only some of the changed files | 4 |
| gemma-4-31b-it | Search (A) | OK success | 33 |
| gpt-oss-20b | Baseline | F0 cannot run: prompt over the size cap | 26 |
| gpt-oss-20b | Baseline | F1 no answer: empty or unparseable output | 4 |
| gpt-oss-20b | Baseline | F1 no answer: reasoning ran out of tokens | 12 |
| gpt-oss-20b | Baseline | F3 wrong file: right package, wrong module | 7 |
| gpt-oss-20b | Baseline | F4 wrong file: wrong part of the codebase | 6 |
| gpt-oss-20b | Baseline | F6 right file, function names invented | 14 |
| gpt-oss-20b | Baseline | F7 right file, wrong (existing) function | 4 |
| gpt-oss-20b | Baseline | F8 partial: found only some of the changed files | 2 |
| gpt-oss-20b | Baseline | OK success | 16 |
| qwen3.8-27b | Baseline | F0 cannot run: prompt over the size cap | 26 |
| qwen3.8-27b | Baseline | F3 wrong file: right package, wrong module | 7 |
| qwen3.8-27b | Baseline | F4 wrong file: wrong part of the codebase | 2 |
| qwen3.8-27b | Baseline | F6 right file, function names invented | 14 |
| qwen3.8-27b | Baseline | F7 right file, wrong (existing) function | 19 |
| qwen3.8-27b | Baseline | F8 partial: found only some of the changed files | 3 |
| qwen3.8-27b | Baseline | OK success | 20 |
| nemotron-3.5-lightning-30b-a3b | Baseline | F0 cannot run: prompt over the size cap | 26 |
| nemotron-3.5-lightning-30b-a3b | Baseline | F1 no answer: reasoning ran out of tokens | 22 |
| nemotron-3.5-lightning-30b-a3b | Baseline | F3 wrong file: right package, wrong module | 6 |
| nemotron-3.5-lightning-30b-a3b | Baseline | F4 wrong file: wrong part of the codebase | 3 |
| nemotron-3.5-lightning-30b-a3b | Baseline | F6 right file, function names invented | 13 |
| nemotron-3.5-lightning-30b-a3b | Baseline | F7 right file, wrong (existing) function | 6 |
| nemotron-3.5-lightning-30b-a3b | Baseline | F8 partial: found only some of the changed files | 1 |
| nemotron-3.5-lightning-30b-a3b | Baseline | OK success | 14 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | F0 cannot run: prompt over the size cap | 26 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | F1 no answer: reasoning ran out of tokens | 22 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | F2 wrong file: every named path is invented | 2 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | F3 wrong file: right package, wrong module | 6 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | F4 wrong file: wrong part of the codebase | 2 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | F6 right file, function names invented | 11 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | F7 right file, wrong (existing) function | 5 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | F8 partial: found only some of the changed files | 2 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | OK success | 15 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | F0 cannot run: prompt over the size cap | 27 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | F1 no answer: reasoning ran out of tokens | 22 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | F3 wrong file: right package, wrong module | 5 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | F4 wrong file: wrong part of the codebase | 2 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | F6 right file, function names invented | 10 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | F7 right file, wrong (existing) function | 7 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | F8 partial: found only some of the changed files | 1 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | OK success | 17 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | F0 cannot run: prompt over the size cap | 26 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | F1 no answer: reasoning ran out of tokens | 22 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | F3 wrong file: right package, wrong module | 6 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | F4 wrong file: wrong part of the codebase | 3 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | F5 right file, but no function named in it | 1 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | F6 right file, function names invented | 2 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | F7 right file, wrong (existing) function | 7 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | F8 partial: found only some of the changed files | 3 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | OK success | 21 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | F1 no answer: reasoning ran out of tokens | 38 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | F3 wrong file: right package, wrong module | 5 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | F4 wrong file: wrong part of the codebase | 2 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | F6 right file, function names invented | 2 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | F7 right file, wrong (existing) function | 11 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | F8 partial: found only some of the changed files | 3 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | OK success | 30 |
| vote(all models) | Vote (C) | F1 no answer: empty or unparseable output | 26 |
| vote(all models) | Vote (C) | F3 wrong file: right package, wrong module | 5 |
| vote(all models) | Vote (C) | F4 wrong file: wrong part of the codebase | 2 |
| vote(all models) | Vote (C) | F6 right file, function names invented | 12 |
| vote(all models) | Vote (C) | F7 right file, wrong (existing) function | 19 |
| vote(all models) | Vote (C) | F8 partial: found only some of the changed files | 3 |
| vote(all models) | Vote (C) | OK success | 24 |

### Cost (2025+ bugs, run 1: each call counted once, over-cap prompts cost nothing)

| Model | Technique | Calls | Tokens | Tokens/bug | Tokens per correct file | Tokens per correct function |
|---|---|---|---|---|---|---|
| gemma-4-31b-it | Baseline | 65 | 288,329 | 3,168 | 8,009 | 16,018 |
| gemma-4-31b-it | Check (B) | 114 | 474,169 | 5,211 | 13,946 | 27,892 |
| gemma-4-31b-it | Check, no code (abl.) | 114 | 415,616 | 4,567 | 11,875 | 24,448 |
| gemma-4-31b-it | Examples (E) | 65 | 312,816 | 3,438 | 7,275 | 13,601 |
| gemma-4-31b-it | Read (A/D) | 114 | 461,661 | 5,073 | 12,824 | 17,756 |
| gemma-4-31b-it | Search (A) | 91 | 447,378 | 4,916 | 8,441 | 15,978 |
| gemma-4-31b-it | Search, paths only (abl.) | 91 | 301,158 | 3,309 | 7,004 | 13,689 |
| gpt-oss-20b | Baseline | 65 | 228,751 | 2,514 | 7,379 | 15,250 |
| qwen3.8-27b | Baseline | 65 | 126,496 | 1,390 | 2,582 | 6,325 |
| nemotron-3.5-lightning-30b-a3b | Baseline | 65 | 330,800 | 3,635 | 11,027 | 25,446 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | 108 | 520,007 | 5,714 | 17,931 | 34,667 |
| nemotron-3.5-lightning-30b-a3b | Check, no code (abl.) | 108 | 469,956 | 5,164 | 15,160 | 36,150 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | 64 | 335,239 | 3,684 | 9,860 | 23,946 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | 108 | 531,712 | 5,843 | 16,616 | 25,320 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | 91 | 534,320 | 5,872 | 11,616 | 18,425 |
| nemotron-3.5-lightning-30b-a3b | Search, paths only (abl.) | 91 | 367,637 | 4,040 | 7,353 | 13,616 |
