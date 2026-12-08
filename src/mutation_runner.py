"""
Runs a pytest suite against every mutant of a target module and diagnoses
why each surviving mutant survived.

Survivor diagnosis follows the reach / infect / propagate split named in the
survey's Gap 2:

    not_reached              no test executes the mutated location
    reached_not_infected     executed, but no test input makes the original and
                             mutated expression evaluate differently
                             (missing boundary input, or an equivalent mutant)
    infected_not_detected    some test produced a different intermediate value,
                             but no assertion caught it (the fault did not
                             propagate to a checked output, or the oracle is weak)
    reached_unmeasured       executed; infection cannot be measured safely for
                             this operator (statement deletion, or an expression
                             containing a call)
    unknown                  instrumentation failed or timed out
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from pathlib import Path

from src.mutator import Mutant, generate_mutants

DIAGNOSES = ["not_reached", "reached_not_infected", "infected_not_detected",
             "reached_unmeasured", "unknown"]


@dataclass
class MutationReport:
    total: int
    killed: int
    timeouts: int
    survivors: list[dict] = field(default_factory=list)
    seconds: float = 0.0

    @property
    def score(self) -> float:
        return (self.killed + self.timeouts) / self.total if self.total else 0.0

    def diagnosis_counts(self) -> dict:
        counts = {d: 0 for d in DIAGNOSES}
        for s in self.survivors:
            counts[s.get("diagnosis", "unknown")] += 1
        return counts

    def as_dict(self) -> dict:
        return {"mutation_score": round(self.score, 4), "total": self.total,
                "killed": self.killed, "timeouts": self.timeouts,
                "survived": len(self.survivors),
                "diagnosis_counts": self.diagnosis_counts(),
                "seconds": round(self.seconds, 2), "survivors": self.survivors}


# --------------------------------------------------------------------------
# Running pytest in an isolated temporary folder
# --------------------------------------------------------------------------
def run_pytest(module_name: str, module_source: str, test_source: str,
               timeout: float, junit: bool = False, env_extra: dict | None = None):
    """Run the test source against the given module source.

    Returns (returncode or "timeout", output, junit_xml_text or None).
    """
    workdir = Path(tempfile.mkdtemp(prefix="mg_"))
    try:
        (workdir / f"{module_name}.py").write_text(module_source, encoding="utf-8")
        test_name = f"test_{module_name}.py"
        (workdir / test_name).write_text(test_source, encoding="utf-8")
        (workdir / "pytest.ini").write_text("[pytest]\n", encoding="utf-8")
        cmd = [sys.executable, "-m", "pytest", test_name, "-q", "-x",
               "-p", "no:cacheprovider", "-c", "pytest.ini", "--rootdir", "."]
        if junit:
            cmd.remove("-x")
            cmd += ["--junitxml", "junit.xml"]
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONPATH=str(workdir))
        env.update(env_extra or {})
        try:
            proc = subprocess.run(cmd, cwd=workdir, capture_output=True, text=True,
                                  timeout=timeout, env=env)
        except subprocess.TimeoutExpired:
            return "timeout", "", None
        xml = None
        if junit and (workdir / "junit.xml").exists():
            xml = (workdir / "junit.xml").read_text(encoding="utf-8", errors="ignore")
        return proc.returncode, proc.stdout + proc.stderr, xml
    finally:
        shutil.rmtree(workdir, ignore_errors=True)


def _diagnose(module_name: str, mutant: Mutant, test_source: str, timeout: float) -> str:
    if not mutant.probe_source:
        return "unknown"
    out = Path(tempfile.mkdtemp(prefix="mgprobe_")) / "probe.json"
    try:
        rc, _, _ = run_pytest(module_name, mutant.probe_source, test_source, timeout,
                              env_extra={"MG_PROBE_OUT": str(out)})
        if rc != 0 or not out.exists():
            return "unknown"
        state = json.loads(out.read_text())
    finally:
        shutil.rmtree(out.parent, ignore_errors=True)
    if not state.get("reached"):
        return "not_reached"
    if not mutant.infection_measurable or not state.get("compared"):
        return "reached_unmeasured"
    return "infected_not_detected" if state.get("infected") else "reached_not_infected"


# --------------------------------------------------------------------------
# Main entry point
# --------------------------------------------------------------------------
def analyze(target_path: Path, test_source: str | None, workers: int | None = None,
            diagnose: bool = True) -> MutationReport:
    """Mutation analysis of `target_path` with the given test suite source.

    The suite must already pass on the original code (see suite_manager).
    An empty / None suite means every mutant survives unreached.
    """
    start = time.time()
    target_path = Path(target_path)
    module_name = target_path.stem
    source = target_path.read_text(encoding="utf-8")
    mutants = generate_mutants(source)
    workers = workers or max(1, min(8, (os.cpu_count() or 2)))

    if not test_source or not test_source.strip():
        survivors = [dict(m.as_dict(), diagnosis="not_reached") for m in mutants]
        return MutationReport(len(mutants), 0, 0, survivors, time.time() - start)

    t0 = time.time()
    rc, output, _ = run_pytest(module_name, source, test_source, timeout=120)
    baseline = time.time() - t0
    if rc != 0:
        raise RuntimeError(f"Test suite does not pass on the original code:\n{output[-2000:]}")
    timeout = max(10.0, baseline * 10)

    def run_one(m: Mutant):
        rc, _, _ = run_pytest(module_name, m.source, test_source, timeout)
        return m, rc

    killed = timeouts = 0
    surviving: list[Mutant] = []
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for m, rc in pool.map(run_one, mutants):
            if rc == "timeout":
                timeouts += 1
            elif rc == 0:
                surviving.append(m)
            else:
                killed += 1

    survivors = []
    if diagnose and surviving:
        with ThreadPoolExecutor(max_workers=workers) as pool:
            diags = list(pool.map(lambda m: _diagnose(module_name, m, test_source, timeout), surviving))
    else:
        diags = ["unknown"] * len(surviving)
    for m, d in zip(surviving, diags):
        survivors.append(dict(m.as_dict(), diagnosis=d))
    return MutationReport(len(mutants), killed, timeouts, survivors, time.time() - start)
