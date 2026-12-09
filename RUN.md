# How to run the final experiments (laptop)

All commands run in `~/Desktop/soen6141-fl`. Keys stay in your terminal only, never in files.

```bash
cd ~/Desktop/soen6141-fl
sudo apt install -y python3-matplotlib git     # once
```

## 0. Keys (every new terminal)

```bash
export GITHUB_TOKEN=...        # github.com/settings/tokens (classic, no scopes)
export GROQ_API_KEY=...        # console.groq.com/keys
export CEREBRAS_API_KEY=...    # cloud.cerebras.ai
export GEMINI_API_KEY=...      # aistudio.google.com/apikey
export OPENROUTER_API_KEY=...  # openrouter.ai/keys
```

## 1. Mine (already running)

```bash
python3 -u mine_benchmark.py --repos <new candidates> --since 2025-01-01 --until 2026-10-31 --max-prs 300 --out data_new
python3 -u mine_benchmark.py --repos Textualize/rich psf/black pydantic/pydantic pytest-dev/pytest --since 2022-01-01 --until 2023-12-31 --max-prs 200 --out data_old
```

## 2. Build the evaluation sets (seconds)

```bash
python3 make_sets.py --new-repos <the 4 chosen new projects>
```
Then read `data/review_final.md`; put any non-bug in `data/excluded.tsv` (`id<TAB>reason`) and run it again.

## 3. Prepare (clones the projects once; 5-15 minutes)

```bash
python3 fl_run.py --bench data/eval_new.jsonl --prepare
python3 fl_run.py --bench data/eval_old.jsonl --prepare
```

## 4. Run: one terminal per service, all at the same time

Each terminal needs its key exported. Every command can be stopped and re-run: finished calls come from the cache.

**Terminal A: Cerebras (Llama), Phase 3 + 3 runs**
```bash
python3 -u fl_run.py --bench data/eval_new.jsonl --models cerebras:MODEL_ID \
  --techniques baseline search search_paths read check check_nocode examples 2>&1 | tee log_cerebras.txt
python3 -u fl_run.py --bench data/eval_new.jsonl --models cerebras:MODEL_ID --techniques baseline --runs 2 3
python3 -u fl_run.py --bench data/eval_old.jsonl --models cerebras:MODEL_ID --techniques baseline
```

**Terminal B: Google (Gemma), the same three commands with `google:MODEL_ID`**

**Terminal C: Groq (gpt-oss + Qwen), baseline on the new bugs and the old bugs**
```bash
python3 -u fl_run.py --bench data/eval_new.jsonl --models groq:openai/gpt-oss-20b groq:qwen/qwen3.8-27b --techniques baseline 2>&1 | tee log_groq.txt
python3 -u fl_run.py --bench data/eval_old.jsonl --models groq:openai/gpt-oss-20b groq:qwen/qwen3.8-27b --techniques baseline
```

**Terminal D: OpenRouter (DeepSeek R1, size reference), baseline only**
```bash
python3 -u fl_run.py --bench data/eval_new.jsonl --models openrouter:deepseek/deepseek-r1:free --techniques baseline 2>&1 | tee log_openrouter.txt
```

If a terminal prints `daily quota reached`, that service is done for today; the rest keep going.

## 5. Analyze (any time, as often as you like)

```bash
python3 analyze.py
```
Upload `results/analysis/` (and `results/runs.jsonl`, `results/cost_log_v2.csv`) to Claude.
