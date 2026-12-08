"""
Where results are stored.

By default everything goes inside the project (results/, tests_generated/).
Set MG_DATA_DIR in .env to keep ALL experiment data in a separate folder, e.g.

    MG_DATA_DIR=C:\\mg_data

Then replacing, re-extracting or re-cloning the project folder can never delete
your results, generated tests or the cached LLM replies (which make re-runs free).
"""
from __future__ import annotations

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load_env_value(key: str) -> str | None:
    if os.getenv(key):
        return os.getenv(key)
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line.startswith(key + "="):
                return line.split("=", 1)[1].split(" #")[0].strip().strip('"').strip("'")
    return None


_data = _load_env_value("MG_DATA_DIR")
DATA_DIR = Path(_data).expanduser() if _data else ROOT
RESULTS_DIR = DATA_DIR / "results"
GENERATED_DIR = DATA_DIR / "tests_generated"
CACHE_DIR = RESULTS_DIR / ".llm_cache"
PAPER_RESULTS_DIR = ROOT / "paper" / "results"

RESULTS_DIR.mkdir(parents=True, exist_ok=True)
GENERATED_DIR.mkdir(parents=True, exist_ok=True)


def run_dir(run_id: str) -> Path:
    return RESULTS_DIR / run_id
