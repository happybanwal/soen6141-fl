
### Main results, 2025+ bugs (run 1)

| Model | Technique | n | Valid | File@1 | File@5 | All files@5 | File MRR | Func@1 | PRIMARY: Func@1, fair subset [95% CI] |
|---|---|---|---|---|---|---|---|---|---|
| gemma-4-31b-it | Baseline | 154 | 54% | 36% | 42% | 38% | 0.39 | 19% | 11% [5%–18%] |
| gemma-4-31b-it | Search (A) | 154 | 81% | 66% | 69% | 61% | 0.67 | 41% | 27% [19%–36%] |
| gemma-4-31b-it | Search, paths only (abl.) | 154 | 81% | 56% | 64% | 56% | 0.59 | 30% | 16% [9%–25%] |
| gemma-4-31b-it | Read (A/D) | 154 | 54% | 39% | 40% | 36% | 0.39 | 28% | 21% [12%–29%] |
| gemma-4-31b-it | Check (B) | 154 | 54% | 34% | 39% | 36% | 0.36 | 20% | 13% [7%–21%] |
| gemma-4-31b-it | Check, no code (abl.) | 154 | 54% | 36% | 41% | 38% | 0.38 | 19% | 11% [5%–19%] |
| gemma-4-31b-it | Examples (E) | 154 | 57% | 42% | 44% | 39% | 0.43 | 24% | 18% [10%–25%] |
| gemma-4-31b-it | Search + Read (composed) | 154 | 81% | 65% | 67% | 58% | 0.66 | 47% | 33% [24%–42%] |
| gpt-oss-20b | Baseline | 154 | 55% | 30% | 34% | 29% | 0.32 | 15% | 6% [2%–11%] |
| qwen3.8-27b | Baseline | 154 | 67% | 49% | 56% | 50% | 0.52 | 21% | 14% [7%–23%] |
| nemotron-3.5-lightning-30b-a3b | Baseline | 154 | 46% | 31% | 33% | 31% | 0.32 | 14% | 6% [2%–11%] |
| nemotron-3.5-lightning-30b-a3b | Search (A) | 154 | 56% | 47% | 47% | 44% | 0.47 | 30% | 16% [9%–25%] |
| nemotron-3.5-lightning-30b-a3b | Search, paths only (abl.) | 154 | 69% | 49% | 56% | 49% | 0.52 | 26% | 12% [6%–20%] |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | 154 | 46% | 31% | 32% | 29% | 0.32 | 21% | 13% [7%–21%] |
| nemotron-3.5-lightning-30b-a3b | Check (B) | 154 | 46% | 30% | 33% | 30% | 0.31 | 16% | 8% [3%–14%] |
| nemotron-3.5-lightning-30b-a3b | Check, no code (abl.) | 154 | 46% | 30% | 32% | 30% | 0.31 | 14% | 6% [2%–11%] |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | 154 | 45% | 33% | 36% | 31% | 0.34 | 17% | 9% [4%–15%] |
| nemotron-3.5-lightning-30b-a3b | Search + Read (composed) | 154 | 56% | 46% | 46% | 42% | 0.46 | 31% | 16% [9%–24%] |
| vote(all models) | Vote (C) | 154 | 67% | 47% | 58% | 52% | 0.52 | 23% | 15% [8%–23%] |

### Paired comparison with the baseline (primary metric, same bugs): fixed / broken / sign-test p

| Model | Technique | Fixed | Broken | p |
|---|---|---|---|---|
| gemma-4-31b-it | Check (B) | 3 | 1 | 0.625 |
| gemma-4-31b-it | Check, no code (abl.) | 0 | 0 | 1.000 |
| gemma-4-31b-it | Examples (E) | 7 | 1 | 0.070 |
| gemma-4-31b-it | Read (A/D) | 9 | 0 | 0.004 |
| gemma-4-31b-it | Search (A) | 16 | 1 | 0.000 |
| gemma-4-31b-it | Search + Read (composed) | 23 | 2 | 0.000 |
| gemma-4-31b-it | Search, paths only (abl.) | 8 | 3 | 0.227 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | 2 | 0 | 0.500 |
| nemotron-3.5-lightning-30b-a3b | Check, no code (abl.) | 0 | 0 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | 5 | 2 | 0.453 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | 7 | 0 | 0.016 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | 12 | 2 | 0.013 |
| nemotron-3.5-lightning-30b-a3b | Search + Read (composed) | 12 | 2 | 0.013 |
| nemotron-3.5-lightning-30b-a3b | Search, paths only (abl.) | 8 | 2 | 0.109 |

### Paired tests against the baseline: difference with 95% CI, sign-test p and Holm-adjusted p

| Model | Technique | Metric and subset | Bugs | Fixed | Broken | Difference [95% CI] | p | p (Holm) |
|---|---|---|---|---|---|---|---|---|
| gemma-4-31b-it | Search (A) | File@1, all bugs | 154 | 53 | 7 | +30 pts [+21, +39] | 0.000 | 0.000 |
| gemma-4-31b-it | Search, paths only (abl.) | File@1, all bugs | 154 | 39 | 8 | +20 pts [+12, +29] | 0.000 | 0.000 |
| gemma-4-31b-it | Read (A/D) | File@1, all bugs | 154 | 5 | 0 | +3 pts [+1, +6] | 0.062 | 0.188 |
| gemma-4-31b-it | Check (B) | File@1, all bugs | 154 | 2 | 5 | -2 pts [-5, +1] | 0.453 | 0.906 |
| gemma-4-31b-it | Check, no code (abl.) | File@1, all bugs | 154 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |
| gemma-4-31b-it | Examples (E) | File@1, all bugs | 154 | 13 | 3 | +6 pts [+2, +12] | 0.021 | 0.085 |
| gemma-4-31b-it | Search + Read (composed) | File@1, all bugs | 154 | 52 | 7 | +29 pts [+20, +38] | 0.000 | 0.000 |
| gemma-4-31b-it | Search (A) | Func@1, fair bugs (primary) | 97 | 16 | 1 | +15 pts [+8, +24] | 0.000 | 0.002 |
| gemma-4-31b-it | Search, paths only (abl.) | Func@1, fair bugs (primary) | 97 | 8 | 3 | +5 pts [-1, +11] | 0.227 | 0.680 |
| gemma-4-31b-it | Read (A/D) | Func@1, fair bugs (primary) | 97 | 9 | 0 | +9 pts [+4, +15] | 0.004 | 0.020 |
| gemma-4-31b-it | Check (B) | Func@1, fair bugs (primary) | 97 | 3 | 1 | +2 pts [-2, +6] | 0.625 | 1.000 |
| gemma-4-31b-it | Check, no code (abl.) | Func@1, fair bugs (primary) | 97 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |
| gemma-4-31b-it | Examples (E) | Func@1, fair bugs (primary) | 97 | 7 | 1 | +6 pts [+1, +12] | 0.070 | 0.281 |
| gemma-4-31b-it | Search + Read (composed) | Func@1, fair bugs (primary) | 97 | 23 | 2 | +22 pts [+13, +31] | 0.000 | 0.000 |
| gemma-4-31b-it | Search (A) | File@1, projects > 200 files | 55 | 28 | 2 | +47 pts [+33, +62] | 0.000 | 0.000 |
| gemma-4-31b-it | Search, paths only (abl.) | File@1, projects > 200 files | 55 | 28 | 2 | +47 pts [+31, +62] | 0.000 | 0.000 |
| gemma-4-31b-it | Read (A/D) | File@1, projects > 200 files | 55 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |
| gemma-4-31b-it | Check (B) | File@1, projects > 200 files | 55 | 0 | 1 | -2 pts [-5, +0] | 1.000 | 1.000 |
| gemma-4-31b-it | Check, no code (abl.) | File@1, projects > 200 files | 55 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |
| gemma-4-31b-it | Examples (E) | File@1, projects > 200 files | 55 | 2 | 0 | +4 pts [+0, +9] | 0.500 | 1.000 |
| gemma-4-31b-it | Search + Read (composed) | File@1, projects > 200 files | 55 | 27 | 2 | +45 pts [+29, +60] | 0.000 | 0.000 |
| gemma-4-31b-it | Search (A) | Func@1, projects > 200 files | 49 | 18 | 0 | +37 pts [+24, +49] | 0.000 | 0.000 |
| gemma-4-31b-it | Search, paths only (abl.) | Func@1, projects > 200 files | 49 | 13 | 1 | +24 pts [+12, +37] | 0.002 | 0.009 |
| gemma-4-31b-it | Read (A/D) | Func@1, projects > 200 files | 49 | 2 | 0 | +4 pts [+0, +10] | 0.500 | 1.000 |
| gemma-4-31b-it | Check (B) | Func@1, projects > 200 files | 49 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |
| gemma-4-31b-it | Check, no code (abl.) | Func@1, projects > 200 files | 49 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |
| gemma-4-31b-it | Examples (E) | Func@1, projects > 200 files | 49 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |
| gemma-4-31b-it | Search + Read (composed) | Func@1, projects > 200 files | 49 | 20 | 0 | +41 pts [+27, +55] | 0.000 | 0.000 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | File@1, all bugs | 154 | 39 | 14 | +16 pts [+7, +25] | 0.001 | 0.005 |
| nemotron-3.5-lightning-30b-a3b | Search, paths only (abl.) | File@1, all bugs | 154 | 42 | 14 | +18 pts [+10, +28] | 0.000 | 0.002 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | File@1, all bugs | 154 | 2 | 1 | +1 pts [-1, +3] | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | File@1, all bugs | 154 | 1 | 2 | -1 pts [-3, +1] | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Check, no code (abl.) | File@1, all bugs | 154 | 1 | 2 | -1 pts [-3, +1] | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | File@1, all bugs | 154 | 14 | 10 | +3 pts [-3, +9] | 0.541 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Search + Read (composed) | File@1, all bugs | 154 | 38 | 14 | +16 pts [+7, +25] | 0.001 | 0.006 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | Func@1, fair bugs (primary) | 97 | 12 | 2 | +10 pts [+3, +18] | 0.013 | 0.091 |
| nemotron-3.5-lightning-30b-a3b | Search, paths only (abl.) | Func@1, fair bugs (primary) | 97 | 8 | 2 | +6 pts [+0, +12] | 0.109 | 0.438 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | Func@1, fair bugs (primary) | 97 | 7 | 0 | +7 pts [+2, +12] | 0.016 | 0.091 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | Func@1, fair bugs (primary) | 97 | 2 | 0 | +2 pts [+0, +5] | 0.500 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Check, no code (abl.) | Func@1, fair bugs (primary) | 97 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | Func@1, fair bugs (primary) | 97 | 5 | 2 | +3 pts [-2, +8] | 0.453 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Search + Read (composed) | Func@1, fair bugs (primary) | 97 | 12 | 2 | +10 pts [+3, +18] | 0.013 | 0.091 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | File@1, projects > 200 files | 55 | 25 | 4 | +38 pts [+22, +55] | 0.000 | 0.001 |
| nemotron-3.5-lightning-30b-a3b | Search, paths only (abl.) | File@1, projects > 200 files | 55 | 28 | 2 | +47 pts [+31, +62] | 0.000 | 0.000 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | File@1, projects > 200 files | 55 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | File@1, projects > 200 files | 55 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Check, no code (abl.) | File@1, projects > 200 files | 55 | 0 | 1 | -2 pts [-5, +0] | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | File@1, projects > 200 files | 55 | 0 | 1 | -2 pts [-5, +0] | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Search + Read (composed) | File@1, projects > 200 files | 55 | 25 | 4 | +38 pts [+22, +55] | 0.000 | 0.001 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | Func@1, projects > 200 files | 49 | 17 | 0 | +35 pts [+22, +49] | 0.000 | 0.000 |
| nemotron-3.5-lightning-30b-a3b | Search, paths only (abl.) | Func@1, projects > 200 files | 49 | 16 | 0 | +33 pts [+20, +47] | 0.000 | 0.000 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | Func@1, projects > 200 files | 49 | 2 | 0 | +4 pts [+0, +10] | 0.500 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | Func@1, projects > 200 files | 49 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Check, no code (abl.) | Func@1, projects > 200 files | 49 | 0 | 1 | -2 pts [-6, +0] | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | Func@1, projects > 200 files | 49 | 0 | 0 | +0 pts [+0, +0] | 1.000 | 1.000 |
| nemotron-3.5-lightning-30b-a3b | Search + Read (composed) | Func@1, projects > 200 files | 49 | 17 | 0 | +35 pts [+22, +49] | 0.000 | 0.000 |

### Composition: Search + Read compared with each of its parts (paired, same bugs)

| Model | Compared with | Metric and subset | Bugs | Better | Worse | Difference [95% CI] | p |
|---|---|---|---|---|---|---|---|
| gemma-4-31b-it | vs Search (A) | File@1, all bugs | 154 | 0 | 1 | -1 pts [-2, +0] | 1.000 |
| gemma-4-31b-it | vs Search (A) | Func@1, fair bugs (primary) | 97 | 8 | 2 | +6 pts [+0, +12] | 0.109 |
| gemma-4-31b-it | vs Search (A) | File@1, projects > 200 files | 55 | 0 | 1 | -2 pts [-7, +0] | 1.000 |
| gemma-4-31b-it | vs Search (A) | Func@1, projects > 200 files | 49 | 4 | 2 | +4 pts [-6, +14] | 0.688 |
| gemma-4-31b-it | vs Read (A/D) | File@1, all bugs | 154 | 50 | 10 | +26 pts [+17, +34] | 0.000 |
| gemma-4-31b-it | vs Read (A/D) | Func@1, fair bugs (primary) | 97 | 17 | 5 | +12 pts [+3, +22] | 0.017 |
| gemma-4-31b-it | vs Read (A/D) | File@1, projects > 200 files | 55 | 27 | 2 | +45 pts [+29, +60] | 0.000 |
| gemma-4-31b-it | vs Read (A/D) | Func@1, projects > 200 files | 49 | 18 | 0 | +37 pts [+24, +49] | 0.000 |
| nemotron-3.5-lightning-30b-a3b | vs Search (A) | File@1, all bugs | 154 | 0 | 1 | -1 pts [-2, +0] | 1.000 |
| nemotron-3.5-lightning-30b-a3b | vs Search (A) | Func@1, fair bugs (primary) | 97 | 3 | 3 | +0 pts [-5, +5] | 1.000 |
| nemotron-3.5-lightning-30b-a3b | vs Search (A) | File@1, projects > 200 files | 55 | 0 | 0 | +0 pts [+0, +0] | 1.000 |
| nemotron-3.5-lightning-30b-a3b | vs Search (A) | Func@1, projects > 200 files | 49 | 2 | 2 | +0 pts [-8, +8] | 1.000 |
| nemotron-3.5-lightning-30b-a3b | vs Read (A/D) | File@1, all bugs | 154 | 38 | 15 | +15 pts [+6, +24] | 0.002 |
| nemotron-3.5-lightning-30b-a3b | vs Read (A/D) | Func@1, fair bugs (primary) | 97 | 8 | 5 | +3 pts [-4, +10] | 0.581 |
| nemotron-3.5-lightning-30b-a3b | vs Read (A/D) | File@1, projects > 200 files | 55 | 25 | 4 | +38 pts [+22, +55] | 0.000 |
| nemotron-3.5-lightning-30b-a3b | vs Read (A/D) | Func@1, projects > 200 files | 49 | 16 | 1 | +31 pts [+16, +45] | 0.000 |

### Sample size needed for the primary-metric gain to reach p < 0.05 (80% power, approximate)

| Model | Technique | Changed bugs needed | Fair bugs needed |
|---|---|---|---|
| gemma-4-31b-it | Search (A) | 8 | 41 |
| gemma-4-31b-it | Search, paths only (abl.) | 36 | 314 |
| gemma-4-31b-it | Read (A/D) | 4 | 42 |
| gemma-4-31b-it | Check (B) | 29 | 701 |
| gemma-4-31b-it | Examples (E) | 12 | 137 |
| gemma-4-31b-it | Search + Read (composed) | 9 | 33 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | 13 | 89 |
| nemotron-3.5-lightning-30b-a3b | Search, paths only (abl.) | 20 | 187 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | 4 | 54 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | 4 | 187 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | 41 | 558 |
| nemotron-3.5-lightning-30b-a3b | Search + Read (composed) | 13 | 89 |

### By whether the report names the buggy file (2025+)

| Model | Technique | Group | n | Valid | File@1 | Func@1 |
|---|---|---|---|---|---|---|
| gemma-4-31b-it | Baseline | names the file | 53 | 43% | 42% | 35% |
| gemma-4-31b-it | Baseline | does not (fair) | 101 | 59% | 33% | 11% |
| gemma-4-31b-it | Search (A) | names the file | 53 | 92% | 89% | 71% |
| gemma-4-31b-it | Search (A) | does not (fair) | 101 | 74% | 53% | 27% |
| gpt-oss-20b | Baseline | names the file | 53 | 47% | 43% | 33% |
| gpt-oss-20b | Baseline | does not (fair) | 101 | 58% | 23% | 6% |
| qwen3.8-27b | Baseline | names the file | 53 | 51% | 49% | 35% |
| qwen3.8-27b | Baseline | does not (fair) | 101 | 75% | 49% | 14% |
| nemotron-3.5-lightning-30b-a3b | Baseline | names the file | 53 | 45% | 43% | 31% |
| nemotron-3.5-lightning-30b-a3b | Baseline | does not (fair) | 101 | 47% | 24% | 6% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | names the file | 53 | 79% | 75% | 58% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | does not (fair) | 101 | 44% | 32% | 16% |

### By error message (traceback) in the report (2025+)

| Model | Technique | Group | n | Valid | File@1 | Func@1 |
|---|---|---|---|---|---|---|
| gemma-4-31b-it | Baseline | has traceback | 14 | 29% | 21% | 9% |
| gemma-4-31b-it | Baseline | no traceback | 140 | 56% | 37% | 20% |
| gemma-4-31b-it | Search (A) | has traceback | 14 | 86% | 79% | 55% |
| gemma-4-31b-it | Search (A) | no traceback | 140 | 80% | 64% | 40% |
| gpt-oss-20b | Baseline | has traceback | 14 | 43% | 36% | 9% |
| gpt-oss-20b | Baseline | no traceback | 140 | 56% | 29% | 16% |
| qwen3.8-27b | Baseline | has traceback | 14 | 57% | 43% | 9% |
| qwen3.8-27b | Baseline | no traceback | 140 | 68% | 49% | 22% |
| nemotron-3.5-lightning-30b-a3b | Baseline | has traceback | 14 | 36% | 29% | 9% |
| nemotron-3.5-lightning-30b-a3b | Baseline | no traceback | 140 | 47% | 31% | 15% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | has traceback | 14 | 64% | 57% | 45% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | no traceback | 140 | 55% | 46% | 29% |

### By number of files the fix changed (2025+)

| Model | Technique | Group | n | Valid | File@1 | Func@1 |
|---|---|---|---|---|---|---|
| gemma-4-31b-it | Baseline | 1 file | 130 | 53% | 36% | 20% |
| gemma-4-31b-it | Baseline | 2-3 files | 24 | 58% | 33% | 13% |
| gemma-4-31b-it | Search (A) | 1 file | 130 | 82% | 65% | 42% |
| gemma-4-31b-it | Search (A) | 2-3 files | 24 | 75% | 67% | 39% |
| gpt-oss-20b | Baseline | 1 file | 130 | 52% | 29% | 16% |
| gpt-oss-20b | Baseline | 2-3 files | 24 | 71% | 33% | 9% |
| qwen3.8-27b | Baseline | 1 file | 130 | 65% | 45% | 23% |
| qwen3.8-27b | Baseline | 2-3 files | 24 | 79% | 67% | 13% |
| nemotron-3.5-lightning-30b-a3b | Baseline | 1 file | 130 | 46% | 33% | 16% |
| nemotron-3.5-lightning-30b-a3b | Baseline | 2-3 files | 24 | 46% | 17% | 4% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | 1 file | 130 | 58% | 50% | 34% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | 2-3 files | 24 | 46% | 29% | 9% |

### By project size: source files at the bug's commit (2025+)

| Model | Technique | Group | n | Valid | File@1 | Func@1 |
|---|---|---|---|---|---|---|
| gemma-4-31b-it | Baseline | small (<75) | 28 | 64% | 25% | 18% |
| gemma-4-31b-it | Baseline | medium (75-200) | 71 | 72% | 54% | 29% |
| gemma-4-31b-it | Baseline | large (>200) | 55 | 25% | 18% | 6% |
| gemma-4-31b-it | Search (A) | small (<75) | 28 | 79% | 57% | 32% |
| gemma-4-31b-it | Search (A) | medium (75-200) | 71 | 82% | 69% | 44% |
| gemma-4-31b-it | Search (A) | large (>200) | 55 | 80% | 65% | 43% |
| gpt-oss-20b | Baseline | small (<75) | 28 | 82% | 43% | 21% |
| gpt-oss-20b | Baseline | medium (75-200) | 71 | 66% | 38% | 21% |
| gpt-oss-20b | Baseline | large (>200) | 55 | 25% | 13% | 4% |
| qwen3.8-27b | Baseline | small (<75) | 28 | 100% | 61% | 21% |
| qwen3.8-27b | Baseline | medium (75-200) | 71 | 83% | 65% | 34% |
| qwen3.8-27b | Baseline | large (>200) | 55 | 29% | 22% | 4% |
| nemotron-3.5-lightning-30b-a3b | Baseline | small (<75) | 28 | 61% | 21% | 14% |
| nemotron-3.5-lightning-30b-a3b | Baseline | medium (75-200) | 71 | 61% | 45% | 21% |
| nemotron-3.5-lightning-30b-a3b | Baseline | large (>200) | 55 | 20% | 16% | 6% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | small (<75) | 28 | 29% | 21% | 14% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | medium (75-200) | 71 | 65% | 51% | 29% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | large (>200) | 55 | 58% | 55% | 41% |

### Memorization check: old (2022-23) vs new (2025+) bugs, same 4 projects

| Model | Technique | Group | n | Valid | File@1 | Func@1 |
|---|---|---|---|---|---|---|
| gemma-4-31b-it | Baseline | 2022-23 | 32 | 66% | 47% | 7% |
| gemma-4-31b-it | Baseline | 2025+ (same 4 projects) | 75 | 81% | 55% | 33% |
| gemma-4-31b-it | Search (A) | 2025+ (same 4 projects) | 75 | 84% | 71% | 42% |
| gpt-oss-20b | Baseline | 2022-23 | 32 | 69% | 38% | 7% |
| gpt-oss-20b | Baseline | 2025+ (same 4 projects) | 75 | 83% | 47% | 25% |
| qwen3.8-27b | Baseline | 2022-23 | 32 | 100% | 69% | 18% |
| qwen3.8-27b | Baseline | 2025+ (same 4 projects) | 75 | 100% | 75% | 37% |
| nemotron-3.5-lightning-30b-a3b | Baseline | 2022-23 | 32 | 66% | 38% | 11% |
| nemotron-3.5-lightning-30b-a3b | Baseline | 2025+ (same 4 projects) | 75 | 71% | 45% | 25% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | 2025+ (same 4 projects) | 75 | 57% | 47% | 27% |

### By when the bug was reported (2025+); Nemotron 3.5 pre-training cutoff = Sep 2025

| Model | Technique | Group | n | Valid | File@1 | Func@1 |
|---|---|---|---|---|---|---|
| gemma-4-31b-it | Baseline | Feb-Aug 2025 | 28 | 46% | 21% | 7% |
| gemma-4-31b-it | Baseline | Sep-Dec 2025 | 28 | 64% | 46% | 15% |
| gemma-4-31b-it | Baseline | 2026 | 98 | 53% | 37% | 24% |
| gemma-4-31b-it | Search (A) | Feb-Aug 2025 | 28 | 64% | 50% | 32% |
| gemma-4-31b-it | Search (A) | Sep-Dec 2025 | 28 | 82% | 71% | 35% |
| gemma-4-31b-it | Search (A) | 2026 | 98 | 85% | 68% | 46% |
| gpt-oss-20b | Baseline | Feb-Aug 2025 | 28 | 46% | 32% | 7% |
| gpt-oss-20b | Baseline | Sep-Dec 2025 | 28 | 64% | 29% | 12% |
| gpt-oss-20b | Baseline | 2026 | 98 | 54% | 30% | 19% |
| qwen3.8-27b | Baseline | Feb-Aug 2025 | 28 | 79% | 50% | 14% |
| qwen3.8-27b | Baseline | Sep-Dec 2025 | 28 | 82% | 54% | 15% |
| qwen3.8-27b | Baseline | 2026 | 98 | 59% | 47% | 25% |
| nemotron-3.5-lightning-30b-a3b | Baseline | Feb-Aug 2025 | 28 | 46% | 21% | 4% |
| nemotron-3.5-lightning-30b-a3b | Baseline | Sep-Dec 2025 | 28 | 57% | 50% | 12% |
| nemotron-3.5-lightning-30b-a3b | Baseline | 2026 | 98 | 43% | 28% | 19% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | Feb-Aug 2025 | 28 | 43% | 36% | 21% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | Sep-Dec 2025 | 28 | 43% | 39% | 12% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | 2026 | 98 | 63% | 52% | 38% |

### By project (2025+)

| Model | Technique | Group | n | Valid | File@1 | Func@1 |
|---|---|---|---|---|---|---|
| gemma-4-31b-it | Baseline | Textualize/rich | 11 | 73% | 64% | 45% |
| gemma-4-31b-it | Baseline | matplotlib/matplotlib | 13 | 46% | 38% | 9% |
| gemma-4-31b-it | Baseline | pallets/flask | 4 | 25% | 25% | 25% |
| gemma-4-31b-it | Baseline | pandas-dev/pandas | 16 | 50% | 31% | 13% |
| gemma-4-31b-it | Baseline | psf/black | 24 | 71% | 25% | 17% |
| gemma-4-31b-it | Baseline | pydantic/pydantic | 16 | 100% | 94% | 53% |
| gemma-4-31b-it | Baseline | pytest-dev/pytest | 24 | 83% | 54% | 30% |
| gemma-4-31b-it | Baseline | python-poetry/poetry | 20 | 35% | 15% | 0% |
| gemma-4-31b-it | Baseline | scikit-learn/scikit-learn | 10 | 0% | 0% | 0% |
| gemma-4-31b-it | Baseline | sympy/sympy | 16 | 0% | 0% | 0% |
| gemma-4-31b-it | Search (A) | Textualize/rich | 11 | 82% | 73% | 55% |
| gemma-4-31b-it | Search (A) | matplotlib/matplotlib | 13 | 69% | 62% | 27% |
| gemma-4-31b-it | Search (A) | pallets/flask | 4 | 75% | 75% | 75% |
| gemma-4-31b-it | Search (A) | pandas-dev/pandas | 16 | 81% | 62% | 53% |
| gemma-4-31b-it | Search (A) | psf/black | 24 | 79% | 54% | 25% |
| gemma-4-31b-it | Search (A) | pydantic/pydantic | 16 | 94% | 94% | 60% |
| gemma-4-31b-it | Search (A) | pytest-dev/pytest | 24 | 83% | 71% | 43% |
| gemma-4-31b-it | Search (A) | python-poetry/poetry | 20 | 70% | 45% | 26% |
| gemma-4-31b-it | Search (A) | scikit-learn/scikit-learn | 10 | 100% | 90% | 71% |
| gemma-4-31b-it | Search (A) | sympy/sympy | 16 | 75% | 56% | 31% |
| gpt-oss-20b | Baseline | Textualize/rich | 11 | 73% | 55% | 18% |
| gpt-oss-20b | Baseline | matplotlib/matplotlib | 13 | 62% | 46% | 9% |
| gpt-oss-20b | Baseline | pallets/flask | 4 | 75% | 50% | 50% |
| gpt-oss-20b | Baseline | pandas-dev/pandas | 16 | 38% | 6% | 7% |
| gpt-oss-20b | Baseline | psf/black | 24 | 83% | 42% | 17% |
| gpt-oss-20b | Baseline | pydantic/pydantic | 16 | 88% | 50% | 33% |
| gpt-oss-20b | Baseline | pytest-dev/pytest | 24 | 83% | 46% | 30% |
| gpt-oss-20b | Baseline | python-poetry/poetry | 20 | 25% | 10% | 0% |
| gpt-oss-20b | Baseline | scikit-learn/scikit-learn | 10 | 0% | 0% | 0% |
| gpt-oss-20b | Baseline | sympy/sympy | 16 | 0% | 0% | 0% |
| qwen3.8-27b | Baseline | Textualize/rich | 11 | 100% | 82% | 36% |
| qwen3.8-27b | Baseline | matplotlib/matplotlib | 13 | 62% | 54% | 0% |
| qwen3.8-27b | Baseline | pallets/flask | 4 | 100% | 75% | 50% |
| qwen3.8-27b | Baseline | pandas-dev/pandas | 16 | 50% | 31% | 13% |
| qwen3.8-27b | Baseline | psf/black | 24 | 100% | 58% | 17% |
| qwen3.8-27b | Baseline | pydantic/pydantic | 16 | 100% | 100% | 60% |
| qwen3.8-27b | Baseline | pytest-dev/pytest | 24 | 100% | 71% | 43% |
| qwen3.8-27b | Baseline | python-poetry/poetry | 20 | 40% | 20% | 0% |
| qwen3.8-27b | Baseline | scikit-learn/scikit-learn | 10 | 0% | 0% | 0% |
| qwen3.8-27b | Baseline | sympy/sympy | 16 | 0% | 0% | 0% |
| nemotron-3.5-lightning-30b-a3b | Baseline | Textualize/rich | 11 | 82% | 64% | 27% |
| nemotron-3.5-lightning-30b-a3b | Baseline | matplotlib/matplotlib | 13 | 46% | 38% | 9% |
| nemotron-3.5-lightning-30b-a3b | Baseline | pallets/flask | 4 | 25% | 0% | 0% |
| nemotron-3.5-lightning-30b-a3b | Baseline | pandas-dev/pandas | 16 | 31% | 25% | 13% |
| nemotron-3.5-lightning-30b-a3b | Baseline | psf/black | 24 | 67% | 25% | 17% |
| nemotron-3.5-lightning-30b-a3b | Baseline | pydantic/pydantic | 16 | 62% | 56% | 33% |
| nemotron-3.5-lightning-30b-a3b | Baseline | pytest-dev/pytest | 24 | 75% | 50% | 26% |
| nemotron-3.5-lightning-30b-a3b | Baseline | python-poetry/poetry | 20 | 30% | 20% | 0% |
| nemotron-3.5-lightning-30b-a3b | Baseline | scikit-learn/scikit-learn | 10 | 0% | 0% | 0% |
| nemotron-3.5-lightning-30b-a3b | Baseline | sympy/sympy | 16 | 0% | 0% | 0% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | Textualize/rich | 11 | 73% | 55% | 36% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | matplotlib/matplotlib | 13 | 54% | 54% | 45% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | pallets/flask | 4 | 25% | 25% | 25% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | pandas-dev/pandas | 16 | 56% | 44% | 47% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | psf/black | 24 | 29% | 21% | 12% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | pydantic/pydantic | 16 | 69% | 69% | 40% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | pytest-dev/pytest | 24 | 71% | 54% | 30% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | python-poetry/poetry | 20 | 50% | 30% | 16% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | scikit-learn/scikit-learn | 10 | 90% | 90% | 57% |
| nemotron-3.5-lightning-30b-a3b | Search (A) | sympy/sympy | 16 | 44% | 44% | 25% |

### Run-to-run variation at temperature 0 (runs 1-3)

| Model | Technique | Bugs | Identical answers | File@1 per run | Std. dev. |
|---|---|---|---|---|---|
| gemma-4-31b-it | Baseline | 154 | 99% | 36% / 36% / 36% | 0.0 pts |
| qwen3.8-27b | Baseline | 91 | 90% | 54% / 54% / 54% | 0.0 pts |
| nemotron-3.5-lightning-30b-a3b | Baseline | 154 | 55% | 31% / 29% / 29% | 1.0 pts |

### Ablations (primary metric)

| Model | Component removed / added | Without | With | Effect |
|---|---|---|---|---|
| gemma-4-31b-it | function lists in Search | 16% | 27% | +10 pts |
| gemma-4-31b-it | showing code in Check | 11% | 13% | +2 pts |
| gemma-4-31b-it | second step of Read (seeing function lists) | 11% | 21% | +9 pts |
| nemotron-3.5-lightning-30b-a3b | function lists in Search | 12% | 16% | +4 pts |
| nemotron-3.5-lightning-30b-a3b | showing code in Check | 6% | 8% | +2 pts |
| nemotron-3.5-lightning-30b-a3b | second step of Read (seeing function lists) | 6% | 13% | +7 pts |

### Failure classification (2025+ bugs, run 1): one cause per bug

| Model | Technique | Cause | Bugs |
|---|---|---|---|
| gemma-4-31b-it | Baseline | F0 cannot run: prompt over the size cap | 51 |
| gemma-4-31b-it | Baseline | F1 no answer: reasoning ran out of tokens | 20 |
| gemma-4-31b-it | Baseline | F3 wrong file: right package, wrong module | 14 |
| gemma-4-31b-it | Baseline | F4 wrong file: wrong part of the codebase | 5 |
| gemma-4-31b-it | Baseline | F5 right file, but no function named in it | 4 |
| gemma-4-31b-it | Baseline | F6 right file, function names invented | 17 |
| gemma-4-31b-it | Baseline | F7 right file, wrong (existing) function | 8 |
| gemma-4-31b-it | Baseline | F8 partial: found only some of the changed files | 3 |
| gemma-4-31b-it | Baseline | OK success | 32 |
| gemma-4-31b-it | Check (B) | F0 cannot run: prompt over the size cap | 51 |
| gemma-4-31b-it | Check (B) | F1 no answer: reasoning ran out of tokens | 20 |
| gemma-4-31b-it | Check (B) | F2 wrong file: every named path is invented | 6 |
| gemma-4-31b-it | Check (B) | F3 wrong file: right package, wrong module | 13 |
| gemma-4-31b-it | Check (B) | F4 wrong file: wrong part of the codebase | 4 |
| gemma-4-31b-it | Check (B) | F5 right file, but no function named in it | 6 |
| gemma-4-31b-it | Check (B) | F6 right file, function names invented | 10 |
| gemma-4-31b-it | Check (B) | F7 right file, wrong (existing) function | 10 |
| gemma-4-31b-it | Check (B) | F8 partial: found only some of the changed files | 3 |
| gemma-4-31b-it | Check (B) | OK success | 31 |
| gemma-4-31b-it | Examples (E) | F0 cannot run: prompt over the size cap | 51 |
| gemma-4-31b-it | Examples (E) | F1 no answer: reasoning ran out of tokens | 15 |
| gemma-4-31b-it | Examples (E) | F3 wrong file: right package, wrong module | 15 |
| gemma-4-31b-it | Examples (E) | F4 wrong file: wrong part of the codebase | 6 |
| gemma-4-31b-it | Examples (E) | F5 right file, but no function named in it | 1 |
| gemma-4-31b-it | Examples (E) | F6 right file, function names invented | 15 |
| gemma-4-31b-it | Examples (E) | F7 right file, wrong (existing) function | 11 |
| gemma-4-31b-it | Examples (E) | F8 partial: found only some of the changed files | 3 |
| gemma-4-31b-it | Examples (E) | OK success | 37 |
| gemma-4-31b-it | Read (A/D) | F0 cannot run: prompt over the size cap | 51 |
| gemma-4-31b-it | Read (A/D) | F1 no answer: reasoning ran out of tokens | 20 |
| gemma-4-31b-it | Read (A/D) | F3 wrong file: right package, wrong module | 14 |
| gemma-4-31b-it | Read (A/D) | F4 wrong file: wrong part of the codebase | 8 |
| gemma-4-31b-it | Read (A/D) | F5 right file, but no function named in it | 2 |
| gemma-4-31b-it | Read (A/D) | F6 right file, function names invented | 3 |
| gemma-4-31b-it | Read (A/D) | F7 right file, wrong (existing) function | 8 |
| gemma-4-31b-it | Read (A/D) | F8 partial: found only some of the changed files | 4 |
| gemma-4-31b-it | Read (A/D) | OK success | 44 |
| gemma-4-31b-it | Search (A) | F1 no answer: reasoning ran out of tokens | 30 |
| gemma-4-31b-it | Search (A) | F2 wrong file: every named path is invented | 3 |
| gemma-4-31b-it | Search (A) | F3 wrong file: right package, wrong module | 4 |
| gemma-4-31b-it | Search (A) | F4 wrong file: wrong part of the codebase | 10 |
| gemma-4-31b-it | Search (A) | F5 right file, but no function named in it | 2 |
| gemma-4-31b-it | Search (A) | F6 right file, function names invented | 6 |
| gemma-4-31b-it | Search (A) | F7 right file, wrong (existing) function | 24 |
| gemma-4-31b-it | Search (A) | F8 partial: found only some of the changed files | 9 |
| gemma-4-31b-it | Search (A) | OK success | 66 |
| gemma-4-31b-it | Search + Read (composed) | F1 no answer: reasoning ran out of tokens | 30 |
| gemma-4-31b-it | Search + Read (composed) | F2 wrong file: every named path is invented | 3 |
| gemma-4-31b-it | Search + Read (composed) | F3 wrong file: right package, wrong module | 7 |
| gemma-4-31b-it | Search + Read (composed) | F4 wrong file: wrong part of the codebase | 11 |
| gemma-4-31b-it | Search + Read (composed) | F5 right file, but no function named in it | 4 |
| gemma-4-31b-it | Search + Read (composed) | F6 right file, function names invented | 3 |
| gemma-4-31b-it | Search + Read (composed) | F7 right file, wrong (existing) function | 15 |
| gemma-4-31b-it | Search + Read (composed) | F8 partial: found only some of the changed files | 10 |
| gemma-4-31b-it | Search + Read (composed) | OK success | 71 |
| gpt-oss-20b | Baseline | F0 cannot run: prompt over the size cap | 51 |
| gpt-oss-20b | Baseline | F1 no answer: empty or unparseable output | 4 |
| gpt-oss-20b | Baseline | F1 no answer: reasoning ran out of tokens | 15 |
| gpt-oss-20b | Baseline | F2 wrong file: every named path is invented | 1 |
| gpt-oss-20b | Baseline | F3 wrong file: right package, wrong module | 19 |
| gpt-oss-20b | Baseline | F4 wrong file: wrong part of the codebase | 11 |
| gpt-oss-20b | Baseline | F6 right file, function names invented | 20 |
| gpt-oss-20b | Baseline | F7 right file, wrong (existing) function | 5 |
| gpt-oss-20b | Baseline | F8 partial: found only some of the changed files | 3 |
| gpt-oss-20b | Baseline | OK success | 25 |
| qwen3.8-27b | Baseline | F0 cannot run: prompt over the size cap | 51 |
| qwen3.8-27b | Baseline | F3 wrong file: right package, wrong module | 13 |
| qwen3.8-27b | Baseline | F4 wrong file: wrong part of the codebase | 3 |
| qwen3.8-27b | Baseline | F6 right file, function names invented | 21 |
| qwen3.8-27b | Baseline | F7 right file, wrong (existing) function | 28 |
| qwen3.8-27b | Baseline | F8 partial: found only some of the changed files | 6 |
| qwen3.8-27b | Baseline | OK success | 32 |
| nemotron-3.5-lightning-30b-a3b | Baseline | F0 cannot run: prompt over the size cap | 51 |
| nemotron-3.5-lightning-30b-a3b | Baseline | F1 no answer: reasoning ran out of tokens | 32 |
| nemotron-3.5-lightning-30b-a3b | Baseline | F3 wrong file: right package, wrong module | 13 |
| nemotron-3.5-lightning-30b-a3b | Baseline | F4 wrong file: wrong part of the codebase | 7 |
| nemotron-3.5-lightning-30b-a3b | Baseline | F6 right file, function names invented | 18 |
| nemotron-3.5-lightning-30b-a3b | Baseline | F7 right file, wrong (existing) function | 8 |
| nemotron-3.5-lightning-30b-a3b | Baseline | F8 partial: found only some of the changed files | 1 |
| nemotron-3.5-lightning-30b-a3b | Baseline | OK success | 24 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | F0 cannot run: prompt over the size cap | 51 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | F1 no answer: reasoning ran out of tokens | 32 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | F2 wrong file: every named path is invented | 2 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | F3 wrong file: right package, wrong module | 13 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | F4 wrong file: wrong part of the codebase | 5 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | F6 right file, function names invented | 16 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | F7 right file, wrong (existing) function | 7 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | F8 partial: found only some of the changed files | 3 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | OK success | 25 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | F0 cannot run: prompt over the size cap | 52 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | F1 no answer: reasoning ran out of tokens | 33 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | F3 wrong file: right package, wrong module | 9 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | F4 wrong file: wrong part of the codebase | 5 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | F5 right file, but no function named in it | 1 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | F6 right file, function names invented | 14 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | F7 right file, wrong (existing) function | 9 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | F8 partial: found only some of the changed files | 4 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | OK success | 27 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | F0 cannot run: prompt over the size cap | 51 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | F1 no answer: reasoning ran out of tokens | 32 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | F3 wrong file: right package, wrong module | 12 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | F4 wrong file: wrong part of the codebase | 9 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | F5 right file, but no function named in it | 1 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | F6 right file, function names invented | 6 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | F7 right file, wrong (existing) function | 9 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | F8 partial: found only some of the changed files | 3 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | OK success | 31 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | F1 no answer: reasoning ran out of tokens | 68 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | F2 wrong file: every named path is invented | 1 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | F3 wrong file: right package, wrong module | 5 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | F4 wrong file: wrong part of the codebase | 7 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | F6 right file, function names invented | 4 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | F7 right file, wrong (existing) function | 17 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | F8 partial: found only some of the changed files | 3 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | OK success | 49 |
| nemotron-3.5-lightning-30b-a3b | Search + Read (composed) | F1 no answer: reasoning ran out of tokens | 68 |
| nemotron-3.5-lightning-30b-a3b | Search + Read (composed) | F2 wrong file: every named path is invented | 2 |
| nemotron-3.5-lightning-30b-a3b | Search + Read (composed) | F3 wrong file: right package, wrong module | 5 |
| nemotron-3.5-lightning-30b-a3b | Search + Read (composed) | F4 wrong file: wrong part of the codebase | 8 |
| nemotron-3.5-lightning-30b-a3b | Search + Read (composed) | F5 right file, but no function named in it | 1 |
| nemotron-3.5-lightning-30b-a3b | Search + Read (composed) | F6 right file, function names invented | 2 |
| nemotron-3.5-lightning-30b-a3b | Search + Read (composed) | F7 right file, wrong (existing) function | 15 |
| nemotron-3.5-lightning-30b-a3b | Search + Read (composed) | F8 partial: found only some of the changed files | 4 |
| nemotron-3.5-lightning-30b-a3b | Search + Read (composed) | OK success | 49 |
| vote(all models) | Vote (C) | F1 no answer: empty or unparseable output | 51 |
| vote(all models) | Vote (C) | F3 wrong file: right package, wrong module | 10 |
| vote(all models) | Vote (C) | F4 wrong file: wrong part of the codebase | 3 |
| vote(all models) | Vote (C) | F6 right file, function names invented | 20 |
| vote(all models) | Vote (C) | F7 right file, wrong (existing) function | 26 |
| vote(all models) | Vote (C) | F8 partial: found only some of the changed files | 6 |
| vote(all models) | Vote (C) | OK success | 38 |

### Cost (2025+ bugs, run 1: each call counted once, over-cap prompts cost nothing)

| Model | Technique | Calls | Tokens | Tokens/bug | Tokens per correct file | Tokens per correct function |
|---|---|---|---|---|---|---|
| gemma-4-31b-it | Baseline | 103 | 432,996 | 2,812 | 7,873 | 15,464 |
| gemma-4-31b-it | Check (B) | 186 | 741,562 | 4,815 | 14,261 | 25,571 |
| gemma-4-31b-it | Check, no code (abl.) | 186 | 650,062 | 4,221 | 11,819 | 23,216 |
| gemma-4-31b-it | Examples (E) | 103 | 482,522 | 3,133 | 7,423 | 13,786 |
| gemma-4-31b-it | Read (A/D) | 186 | 737,295 | 4,788 | 12,288 | 18,432 |
| gemma-4-31b-it | Search (A) | 154 | 768,053 | 4,987 | 7,604 | 12,801 |
| gemma-4-31b-it | Search, paths only (abl.) | 154 | 503,576 | 3,270 | 5,856 | 11,711 |
| gemma-4-31b-it | Search + Read (composed) | 278 | 1,268,280 | 8,236 | 12,683 | 18,651 |
| gpt-oss-20b | Baseline | 103 | 351,648 | 2,283 | 7,645 | 15,984 |
| qwen3.8-27b | Baseline | 103 | 198,900 | 1,292 | 2,652 | 6,416 |
| nemotron-3.5-lightning-30b-a3b | Baseline | 103 | 511,494 | 3,321 | 10,883 | 24,357 |
| nemotron-3.5-lightning-30b-a3b | Check (B) | 174 | 818,833 | 5,317 | 17,801 | 35,601 |
| nemotron-3.5-lightning-30b-a3b | Check, no code (abl.) | 174 | 739,360 | 4,801 | 16,073 | 35,208 |
| nemotron-3.5-lightning-30b-a3b | Examples (E) | 102 | 531,164 | 3,449 | 10,415 | 21,247 |
| nemotron-3.5-lightning-30b-a3b | Read (A/D) | 174 | 852,422 | 5,535 | 17,759 | 28,414 |
| nemotron-3.5-lightning-30b-a3b | Search (A) | 154 | 905,610 | 5,881 | 12,578 | 20,582 |
| nemotron-3.5-lightning-30b-a3b | Search, paths only (abl.) | 154 | 635,640 | 4,128 | 8,475 | 16,727 |
| nemotron-3.5-lightning-30b-a3b | Search + Read (composed) | 240 | 1,316,350 | 8,548 | 18,540 | 29,252 |
