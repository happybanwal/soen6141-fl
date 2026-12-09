"""
One interface to several free, OpenAI-compatible LLM services.

A model is named "<service>:<model id>", for example
    groq:openai/gpt-oss-20b
    groq:qwen/qwen3.8-27b
    cerebras:llama-3.3-70b
    google:gemma-3-27b-it
    mistral:mistral-small-latest
    openrouter:deepseek/deepseek-r1:free

API keys come only from environment variables (never from files or arguments):
    GROQ_API_KEY, CEREBRAS_API_KEY, GEMINI_API_KEY, OPENROUTER_API_KEY, MISTRAL_API_KEY,
    NVIDIA_API_KEY

call() returns a Result with the text, token usage, attempts, and an error category
when the service refused or the output was unusable. Model-side failures are returned,
not raised, so one bad answer never stops a run.
"""
import os
import sys
import time
from dataclasses import dataclass, field

import requests

SERVICES = {
    "groq": ("https://api.groq.com/openai/v1", "GROQ_API_KEY"),
    "cerebras": ("https://api.cerebras.ai/v1", "CEREBRAS_API_KEY"),
    "google": ("https://generativelanguage.googleapis.com/v1beta/openai", "GEMINI_API_KEY"),
    "openrouter": ("https://openrouter.ai/api/v1", "OPENROUTER_API_KEY"),
    "mistral": ("https://api.mistral.ai/v1", "MISTRAL_API_KEY"),
    "nvidia": ("https://integrate.api.nvidia.com/v1", "NVIDIA_API_KEY"),
}

# Minimum seconds between calls to one service, to stay under free-tier request rates.
MIN_GAP = {"groq": 2.5, "cerebras": 2.5, "google": 4.5, "openrouter": 4.0, "mistral": 1.5,
           "nvidia": 2.0}
_last_call = {}


@dataclass
class Result:
    text: str = ""
    usage: dict = field(default_factory=dict)
    attempts: int = 0
    error: str | None = None      # None, "truncated", "tool_use_failed", "too_large", "api_error:<code>", ...
    wall: float = 0.0


def split_spec(spec):
    service, _, model = spec.partition(":")
    if service not in SERVICES or not model:
        raise ValueError(f"model must look like 'service:model', got {spec!r}; "
                         f"services: {', '.join(SERVICES)}")
    return service, model


def have_key(spec):
    service, _ = split_spec(spec)
    return bool(os.environ.get(SERVICES[service][1]))


def _pace(service):
    gap = MIN_GAP.get(service, 2.0)
    wait = _last_call.get(service, 0) + gap - time.time()
    if wait > 0:
        time.sleep(wait)
    _last_call[service] = time.time()


def call(spec, prompt, max_tokens=4096, temperature=0.0, max_attempts=10):
    service, model = split_spec(spec)
    base, key_env = SERVICES[service]
    key = os.environ.get(key_env)
    if not key:
        raise SystemExit(f"Set {key_env} to use {spec}")
    headers = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}
    payload = {"model": model, "temperature": temperature, "max_tokens": max_tokens,
               "messages": [{"role": "user", "content": prompt}]}
    t0 = time.time()
    r = None
    for attempt in range(1, max_attempts + 1):
        _pace(service)
        try:
            r = requests.post(base + "/chat/completions", headers=headers, json=payload, timeout=240)
        except requests.RequestException as e:
            print(f"    network error ({type(e).__name__}), retrying", file=sys.stderr)
            time.sleep(min(60, 5 * attempt))
            continue
        body = r.text.lower()
        # Request bigger than the per-minute token cap: retrying will never help.
        if r.status_code == 413 or "request too large" in body or "context length" in body \
                or "maximum context" in body:
            return Result(error="too_large", attempts=attempt, wall=time.time() - t0)
        if r.status_code == 429 or r.status_code >= 500:
            if "per day" in body or "tokens per day" in body or "requests per day" in body \
                    or "daily" in body:
                return Result(error="daily_quota", attempts=attempt, wall=time.time() - t0)
            wait = float(r.headers.get("retry-after", 0) or 0) or min(90, 2 ** min(attempt, 6))
            print(f"    {service} {r.status_code}, waiting {wait:.0f}s", file=sys.stderr)
            time.sleep(wait + 1)
            continue
        if r.status_code == 400:
            try:
                j = r.json()
                if isinstance(j, list):          # Google returns errors as a list
                    j = j[0] if j else {}
                err = j.get("error", {}) if isinstance(j, dict) else {}
            except (ValueError, AttributeError):
                err = {}
            if isinstance(err, dict) and err.get("code") in ("tool_use_failed", "json_validate_failed"):
                return Result(text=err.get("failed_generation", ""), attempts=attempt,
                              error=err["code"], wall=time.time() - t0)
        if r.status_code != 200:
            return Result(error=f"api_error:{r.status_code}", text=r.text[:300],
                          attempts=attempt, wall=time.time() - t0)
        data = r.json()
        choice = (data.get("choices") or [{}])[0]
        text = (choice.get("message") or {}).get("content") or ""
        error = "truncated" if choice.get("finish_reason") == "length" else None
        return Result(text=text, usage=data.get("usage") or {}, attempts=attempt,
                      error=error, wall=time.time() - t0)
    code = r.status_code if r is not None else "network"
    return Result(error=f"gave_up:{code}", attempts=max_attempts, wall=time.time() - t0)
