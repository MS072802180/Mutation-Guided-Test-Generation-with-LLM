"""
LLM client using only the Python standard library (urllib), so no SDK has to
be installed. Supports three providers, chosen with LLM_PROVIDER in .env:

  gemini  - Google Gemini API (free key: https://aistudio.google.com/apikey)
  ollama  - local models via Ollama (https://ollama.com/download), no key, no cost
  openai  - any OpenAI-compatible endpoint (OpenAI, Groq, OpenRouter, LM Studio...)

Every call records token usage and latency (survey Gap 4: cost reporting).
Replies are cached on disk by prompt hash, so re-running an experiment does
not spend quota again (delete results/.llm_cache to force fresh calls).
"""
from __future__ import annotations

from src.paths import CACHE_DIR
import getpass
import hashlib
import http.client
import json
import socket
import sys
import os
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_env(path: Path = ROOT / ".env") -> None:
    """Minimal .env reader (replaces python-dotenv). Existing env vars win."""
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        value = value.split(" #")[0].strip().strip('"').strip("'")
        os.environ.setdefault(key.strip(), value)


_PLACEHOLDERS = {"", "paste_your_key_here", "your_key"}


def _ask_for_key(var: str, what: str, hint: str, required: bool = True) -> str:
    """Return the user's own API key. No key is stored in this code.

    The key is read from the environment or the .env file. If it is not set,
    the user is asked to type it (input is hidden); it is kept in memory for
    this run only and never written to disk.
    """
    key = os.getenv(var, "").strip()
    if key in _PLACEHOLDERS:
        key = ""
    if not key and sys.stdin is not None and sys.stdin.isatty():
        print(f"{var} is not set ({hint}).")
        key = getpass.getpass(f"Enter your {what} (input is hidden): ").strip()
        if key:
            os.environ[var] = key  # this process only
    if not key and required:
        raise LLMError(f"{var} is missing. Enter it when asked, or set it in a .env file "
                       f"({hint}).")
    return key


@dataclass
class LLMReply:
    text: str
    input_tokens: int = 0
    output_tokens: int = 0     # includes "thinking" tokens where reported
    seconds: float = 0.0
    cached: bool = False


class LLMError(RuntimeError):
    pass


class QuotaExhausted(LLMError):
    """Daily quota used up: waiting will not help until the quota resets."""


def _post(url: str, payload: dict, headers: dict, timeout: int = 300) -> dict:
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, method="POST",
                                 headers={"Content-Type": "application/json", **headers})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _get(url: str, headers: dict, timeout: int = 60) -> dict:
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


class LLMClient:
    def __init__(self, use_cache: bool = True, provider: str | None = None, model: str | None = None):
        load_env()
        self.provider = (provider or os.getenv("LLM_PROVIDER", "gemini")).strip().lower()
        self.use_cache = use_cache
        self.cache_dir = CACHE_DIR
        self.min_interval = float(os.getenv("LLM_MIN_SECONDS_BETWEEN_CALLS",
                                            "4" if self.provider == "gemini" else "0"))
        self._last_call = 0.0
        if self.provider == "gemini":
            self.model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
            self.key = _ask_for_key("GEMINI_API_KEY", "Gemini API key",
                                    "get one free at https://aistudio.google.com/apikey")
        elif self.provider == "ollama":
            self.model = os.getenv("OLLAMA_MODEL", "qwen2.5-coder:7b")
            self.base = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/")
        elif self.provider == "openai":
            self.model = os.getenv("OPENAI_MODEL", "")
            self.base = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
            if not self.model:
                raise LLMError("Set OPENAI_MODEL in .env for the openai provider.")
            self.key = _ask_for_key("OPENAI_API_KEY", "API key for " + self.base,
                                    "leave empty for a local server that needs no key",
                                    required=False)
        else:
            raise LLMError(f"Unknown LLM_PROVIDER '{self.provider}' (use gemini, ollama or openai).")
        if model:
            self.model = model

    @property
    def label(self) -> str:
        return f"{self.provider}:{self.model}"

    # ------------------------------------------------------------------
    def generate(self, prompt: str, cache_tag: str = "") -> LLMReply:
        key = hashlib.sha256(f"{self.label}\n{cache_tag}\n{prompt}".encode()).hexdigest()[:32]
        cache_file = self.cache_dir / f"{key}.json"
        if self.use_cache and cache_file.exists():
            d = json.loads(cache_file.read_text(encoding="utf-8"))
            return LLMReply(d["text"], d["input_tokens"], d["output_tokens"], d["seconds"], cached=True)

        wait = self.min_interval - (time.time() - self._last_call)
        if wait > 0:
            time.sleep(wait)
        reply = self._with_retries(prompt)
        self._last_call = time.time()

        self.cache_dir.mkdir(parents=True, exist_ok=True)
        cache_file.write_text(json.dumps(reply.__dict__), encoding="utf-8")
        return reply

    def _with_retries(self, prompt: str, attempts: int = 5) -> LLMReply:
        delay = 10.0
        for attempt in range(1, attempts + 1):
            start = time.time()
            try:
                reply = getattr(self, f"_{self.provider}")(prompt)
                reply.seconds = time.time() - start
                return reply
            except urllib.error.HTTPError as e:
                body = e.read().decode("utf-8", errors="ignore")[:2000]
                if e.code == 429 and ("PerDay" in body or "per day" in body.lower()):
                    raise QuotaExhausted(
                        "The daily request quota for this model is used up. It resets at "
                        "midnight Pacific time. Re-run with --resume to continue where you "
                        "stopped (finished work is kept).") from None
                if e.code in (429, 500, 502, 503, 504) and attempt < attempts:
                    why = "rate limit / quota" if e.code == 429 else f"server error {e.code}"
                    print(f"    ! {why}; retrying in {delay:.0f}s (attempt {attempt}/{attempts})")
                    time.sleep(delay)
                    delay *= 2
                    continue
                raise LLMError(f"HTTP {e.code} from {self.provider}: {body}") from None
            except (http.client.HTTPException, ConnectionError, TimeoutError, socket.timeout) as e:
                # e.g. "Remote end closed connection without response": transient
                if attempt < attempts:
                    print(f"    ! connection dropped ({type(e).__name__}); retrying in {delay:.0f}s "
                          f"(attempt {attempt}/{attempts})")
                    time.sleep(delay)
                    delay *= 2
                    continue
                raise LLMError(f"Connection problem: {type(e).__name__}: {e}") from None
            except urllib.error.URLError as e:
                if self.provider == "ollama":
                    raise LLMError(f"Cannot reach Ollama at {self.base}. Is the Ollama app running? ({e.reason})") from None
                if attempt < attempts:
                    print(f"    ! network error ({e.reason}); retrying in {delay:.0f}s")
                    time.sleep(delay)
                    delay *= 2
                    continue
                raise LLMError(f"Network error: {e.reason}") from None
        raise LLMError("unreachable")

    # ------------------------------------------------------------------ providers
    def _gemini(self, prompt: str) -> LLMReply:
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent"
        payload = {"contents": [{"role": "user", "parts": [{"text": prompt}]}]}
        # Gemini 3 models reject sampling parameters, so temperature is only
        # sent if you set GEMINI_TEMPERATURE yourself (for older models).
        if os.getenv("GEMINI_TEMPERATURE"):
            payload["generationConfig"] = {"temperature": float(os.environ["GEMINI_TEMPERATURE"])}
        data = _post(url, payload, {"x-goog-api-key": self.key})
        cands = data.get("candidates") or []
        if not cands:
            raise LLMError(f"Gemini returned no candidates: {json.dumps(data)[:400]}")
        parts = cands[0].get("content", {}).get("parts", [])
        text = "".join(p.get("text", "") for p in parts if not p.get("thought"))
        usage = data.get("usageMetadata", {})
        out = usage.get("candidatesTokenCount", 0) + usage.get("thoughtsTokenCount", 0)
        return LLMReply(text, usage.get("promptTokenCount", 0), out)

    def _ollama(self, prompt: str) -> LLMReply:
        # num_ctx: Ollama's default context window is small and it silently
        # truncates longer prompts (feedback prompts include the module, the
        # suite and the survivors), so ask for a larger window explicitly.
        payload = {"model": self.model, "prompt": prompt, "stream": False,
                   "options": {"temperature": float(os.getenv("OLLAMA_TEMPERATURE", "0.2")),
                               "num_ctx": int(os.getenv("OLLAMA_NUM_CTX", "16384")),
                               "num_predict": int(os.getenv("OLLAMA_NUM_PREDICT", "3072"))}}
        data = _post(f"{self.base}/api/generate", payload, {}, timeout=900)
        return LLMReply(data.get("response", ""), data.get("prompt_eval_count", 0), data.get("eval_count", 0))

    def _openai(self, prompt: str) -> LLMReply:
        payload = {"model": self.model, "messages": [{"role": "user", "content": prompt}]}
        if os.getenv("OPENAI_TEMPERATURE"):
            payload["temperature"] = float(os.environ["OPENAI_TEMPERATURE"])
        headers = {"Authorization": f"Bearer {self.key}"} if self.key else {}
        data = _post(f"{self.base}/chat/completions", payload, headers)
        text = data["choices"][0]["message"].get("content") or ""
        usage = data.get("usage", {})
        return LLMReply(text, usage.get("prompt_tokens", 0), usage.get("completion_tokens", 0))

    # ------------------------------------------------------------------ helpers
    def list_models(self) -> list[str]:
        if self.provider == "gemini":
            data = _get("https://generativelanguage.googleapis.com/v1beta/models?pageSize=200",
                        {"x-goog-api-key": self.key})
            return [m["name"].removeprefix("models/") for m in data.get("models", [])
                    if "generateContent" in m.get("supportedGenerationMethods", [])]
        if self.provider == "ollama":
            data = _get(f"{self.base}/api/tags", {})
            return [m["name"] for m in data.get("models", [])]
        headers = {"Authorization": f"Bearer {self.key}"} if self.key else {}
        return [m["id"] for m in _get(f"{self.base}/models", headers).get("data", [])]


def cost_usd(input_tokens: int, output_tokens: int) -> float | None:
    """Dollar cost if PRICE_INPUT_PER_M / PRICE_OUTPUT_PER_M are set in .env."""
    pin, pout = os.getenv("PRICE_INPUT_PER_M"), os.getenv("PRICE_OUTPUT_PER_M")
    if not pin or not pout:
        return None
    return input_tokens / 1e6 * float(pin) + output_tokens / 1e6 * float(pout)
