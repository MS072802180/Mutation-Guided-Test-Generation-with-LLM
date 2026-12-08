"""
Core loop: generate -> validate on original -> mutate -> diagnose survivors
-> re-prompt -> repeat.

mode="mutation"  survivor-guided prompting (survey Category B)
mode="coverage"  coverage-guided prompting (uncovered lines / branch outcomes)
mode="blind"     same loop and budget without mutant info (ablation control)
Iteration 0 is the same vanilla prompt in both modes, so it doubles as the
vanilla-prompting baseline.
"""
from __future__ import annotations

import json
from pathlib import Path

from src.llm_client import LLMClient, cost_usd
from src.mutation_runner import analyze
from src.coverage_runner import measure_coverage
from src.prompt_templates import (BLIND_FEEDBACK, COVERAGE_FEEDBACK, INITIAL_PROMPT, MUTATION_FEEDBACK,
                                  format_coverage_gaps, format_survivors, pick_survivors)
from src.suite_manager import count_tests, merge_and_validate


class IterationEngine:
    def __init__(self, llm: LLMClient, max_iterations: int = 4, mode: str = "mutation",
                 survivors_per_prompt: int = 10, stop_score: float = 1.0,
                 workers: int | None = None):
        assert mode in ("mutation", "coverage", "blind")
        self.llm = llm
        self.max_iterations = max_iterations
        self.mode = mode
        self.survivors_per_prompt = survivors_per_prompt
        self.stop_score = stop_score
        self.workers = workers

    def run(self, target_path: Path, out_dir: Path, repeat: int = 1, suite_name: str = "custom") -> dict:
        target_path = Path(target_path)
        out_dir = Path(out_dir)
        out_dir.mkdir(parents=True, exist_ok=True)
        module = target_path.stem
        source = target_path.read_text(encoding="utf-8")
        suite = ""
        history = []
        tag = f"[{module}/{self.mode}]"

        for i in range(self.max_iterations + 1):
            # ---------------- build prompt ----------------
            if i == 0:
                prompt = INITIAL_PROMPT.format(module_name=module, source_code=source)
            elif self.mode == "mutation":
                shown = pick_survivors(report.survivors, self.survivors_per_prompt)
                prompt = MUTATION_FEEDBACK.format(
                    module_name=module, source_code=source, current_suite=suite or "(empty)",
                    survivors=format_survivors(shown), shown=len(shown),
                    total_survivors=len(report.survivors))
            elif self.mode == "coverage":
                prompt = COVERAGE_FEEDBACK.format(
                    module_name=module, source_code=source, current_suite=suite or "(empty)",
                    line_cov=cov["line_coverage"], branch_cov=cov["branch_coverage"],
                    gaps=format_coverage_gaps(cov))
            else:
                prompt = BLIND_FEEDBACK.format(module_name=module, source_code=source,
                                               current_suite=suite or "(empty)")

            # ---------------- call LLM (one retry if nothing usable) ----------------
            calls, tin, tout, llm_s = 0, 0, 0, 0.0
            merge = None
            for attempt in range(2):
                # Repeat 1 keeps the original cache keys; later repeats get their
                # own keys, so each repeat is an independent sample. Within one
                # repeat both modes share iteration 0 (paired design).
                # Feedback iterations also include the iteration number: if a reply
                # is rejected, the next prompt is identical, and without the number
                # the cache would serve the same bad reply again.
                tag_prefix = "" if repeat == 1 else f"rep{repeat}-"
                if i > 0:
                    tag_prefix += f"iter{i}-"
                reply = self.llm.generate(prompt, cache_tag=f"{tag_prefix}attempt{attempt}")
                calls += 1
                tin += reply.input_tokens
                tout += reply.output_tokens
                llm_s += reply.seconds
                (out_dir / f"llm_reply_iter{i}_attempt{attempt}.txt").write_text(reply.text, encoding="utf-8")
                merge = merge_and_validate(target_path, suite, reply.text, tag=f"it{i}")
                if merge.accepted:
                    break
                print(f"{tag} iter {i}: reply rejected ({merge.rejected_reason or 'no new passing tests'})")
            suite = merge.source

            snapshot = out_dir / f"test_{module}_iter{i}.py"
            snapshot.write_text(suite, encoding="utf-8")
            (out_dir / f"test_{module}.py").write_text(suite, encoding="utf-8")

            # ---------------- mutation analysis ----------------
            report = analyze(target_path, suite, workers=self.workers)
            (out_dir / f"mutation_iter{i}.json").write_text(json.dumps(report.as_dict(), indent=2),
                                                            encoding="utf-8")
            cov = measure_coverage(target_path, suite).as_dict()
            (out_dir / f"coverage_iter{i}.json").write_text(json.dumps(cov, indent=2), encoding="utf-8")
            entry = {
                "target": module, "suite": suite_name, "mode": self.mode, "repeat": repeat, "iteration": i,
                "mutation_score": round(report.score, 4),
                "killed": report.killed + report.timeouts, "total": report.total,
                "survived": len(report.survivors),
                "line_coverage": cov["line_coverage"], "branch_coverage": cov["branch_coverage"],
                **{f"diag_{k}": v for k, v in report.diagnosis_counts().items()},
                "tests_in_suite": count_tests(suite),
                "tests_added": merge.added_tests,
                "tests_removed_failing_on_original": len(merge.removed_failing),
                "reply_rejected": not merge.accepted,
                "llm_calls": calls, "input_tokens": tin, "output_tokens": tout,
                "llm_seconds": round(llm_s, 2), "mutation_seconds": round(report.seconds, 2),
            }
            history.append(entry)
            print(f"{tag} iter {i}: score={report.score:.1%} cov={cov['line_coverage']:.0%}/{cov['branch_coverage']:.0%} "
                  f"killed={entry['killed']}/{report.total} tests={entry['tests_in_suite']} "
                  f"(+{merge.added_tests}, -{len(merge.removed_failing)} failing on original) "
                  f"tokens={tin}+{tout}")

            if report.score >= self.stop_score:
                print(f"{tag} reached stop score; stopping.")
                break
            if not report.survivors:
                break

        summary = summarize(module, self.mode, self.llm.label, history)
        summary.update(repeat=repeat, suite=suite_name, target_path=str(target_path), cache_scheme=2,
                       output_dir=str(out_dir))
        return summary


def summarize(module: str, mode: str, model: str, history: list[dict]) -> dict:
    first, last = history[0], history[-1]
    tin = sum(h["input_tokens"] for h in history)
    tout = sum(h["output_tokens"] for h in history)
    delta_pts = (last["mutation_score"] - first["mutation_score"]) * 100
    feedback_tokens = sum(h["input_tokens"] + h["output_tokens"] for h in history[1:])
    usd = cost_usd(tin, tout)
    return {
        "target": module, "mode": mode, "model": model,
        "initial_score": first["mutation_score"], "final_score": last["mutation_score"],
        "delta_points": round(delta_pts, 2),
        "iterations_run": len(history) - 1,
        "total_mutants": last["total"],
        "final_tests": last["tests_in_suite"],
        "tests_removed_failing_on_original": sum(h["tests_removed_failing_on_original"] for h in history),
        "llm_calls": sum(h["llm_calls"] for h in history),
        "input_tokens": tin, "output_tokens": tout,
        # Gap 4: cost per mutation-score point gained by the feedback rounds
        "feedback_tokens_per_point": round(feedback_tokens / delta_pts, 1) if delta_pts > 0 else None,
        "cost_usd": round(usd, 6) if usd is not None else None,
        "llm_seconds": round(sum(h["llm_seconds"] for h in history), 1),
        "mutation_seconds": round(sum(h["mutation_seconds"] for h in history), 1),
        "final_diagnosis": {k[5:]: v for k, v in last.items() if k.startswith("diag_")},
        "initial_line_coverage": first.get("line_coverage"), "final_line_coverage": last.get("line_coverage"),
        "initial_branch_coverage": first.get("branch_coverage"), "final_branch_coverage": last.get("branch_coverage"),
        "history": history,
    }
