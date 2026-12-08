"""
Mutation score of HumanEval's own hand-written tests (a human baseline).

Deterministic, so results are cached in results/human_baseline.json and only
computed once per target.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

from src.paths import RESULTS_DIR
from src.mutation_runner import analyze

ROOT = Path(__file__).resolve().parent.parent
CACHE = RESULTS_DIR / "human_baseline.json"
PRECOMPUTED = [ROOT / "targets_humaneval" / "human_baseline_precomputed.json",          # shipped
               ROOT / "targets_humaneval_renamed" / "human_baseline_precomputed.json"]


def human_baseline(target_paths: list[Path], workers: int | None = None, verbose: bool = True) -> dict:
    cache = {}
    for pre in PRECOMPUTED:
        if pre.exists():
            cache.update(json.loads(pre.read_text(encoding="utf-8")))
    if CACHE.exists():
        cache.update(json.loads(CACHE.read_text(encoding="utf-8")))
    changed = False
    out = {}
    for path in target_paths:
        path = Path(path)
        test_file = path.parent / "human_tests" / f"test_{path.stem}.py"
        if not test_file.exists():
            continue
        key = hashlib.sha256(path.read_bytes() + test_file.read_bytes()).hexdigest()[:16]
        if path.stem in cache and cache[path.stem].get("key") == key and "survivor_ids" in cache[path.stem]:
            out[path.stem] = cache[path.stem]
            continue
        if verbose:
            print(f"  human baseline: {path.stem}")
        rep = analyze(path, test_file.read_text(encoding="utf-8"), workers=workers)
        cache[path.stem] = out[path.stem] = {
            "key": key, "mutation_score": round(rep.score, 4), "total": rep.total,
            "killed": rep.killed + rep.timeouts, "diagnosis_counts": rep.diagnosis_counts(),
            "survivor_ids": sorted(sv["id"] for sv in rep.survivors)}
        changed = True
    if changed:
        CACHE.parent.mkdir(parents=True, exist_ok=True)
        CACHE.write_text(json.dumps(cache, indent=1), encoding="utf-8")
    return out
