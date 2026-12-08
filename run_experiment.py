"""
Entry point.

  python run_experiment.py --selftest              check the mutation engine (no API key)
  python run_experiment.py --check-llm             send one tiny prompt to your LLM
  python run_experiment.py --list-models           list model names your key can use
  python run_experiment.py --plan --suite all --sample 40 --repeats 3
                                                   show the plan and LLM-call budget, run nothing

  python run_experiment.py --mode both             the 8 hand-written targets, both modes
  python run_experiment.py --suite all --sample 40 --repeats 3 --mode both
                                                   statistical study: 8 hand-written + 40 HumanEval
                                                   targets, 3 independent repeats
  python run_experiment.py --resume 20261112_101500
                                                   continue a stopped run (e.g. after the daily quota)
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

if sys.version_info < (3, 9):
    sys.exit("Python 3.9 or newer is required.")
try:
    import pytest  # noqa: F401
except ImportError:
    sys.exit("pytest is not installed. Run:  python -m pip install -r requirements.txt")

from src.paths import GENERATED_DIR, RESULTS_DIR  # noqa: E402
from src.llm_client import LLMClient, LLMError, QuotaExhausted  # noqa: E402
from src.mutation_runner import analyze  # noqa: E402
from src.mutator import generate_mutants  # noqa: E402
from src.report import write_reports  # noqa: E402

SUITES = {"custom": ROOT / "targets", "humaneval": ROOT / "targets_humaneval",
          "humaneval_renamed": ROOT / "targets_humaneval_renamed"}


# --------------------------------------------------------------------------
# Target selection
# --------------------------------------------------------------------------
def suite_targets(suite: str, min_mutants: int) -> list[Path]:
    files = sorted(p for p in SUITES[suite].glob("*.py") if not p.stem.startswith("_"))
    if suite == "humaneval":
        files = [p for p in files if len(generate_mutants(p.read_text(encoding="utf-8"))) >= min_mutants]
    return files


def select_targets(args) -> list[tuple[str, Path]]:
    if args.targets:
        chosen = []
        for name in args.targets:
            stem = Path(name).stem
            hits = [(s, d / f"{stem}.py") for s, d in SUITES.items() if (d / f"{stem}.py").exists()]
            if not hits:
                sys.exit(f"Target not found: {stem} (looked in {', '.join(d.name for d in SUITES.values())})")
            chosen.append(hits[0])
        return chosen
    chosen = []
    if args.suite in ("custom", "all"):
        chosen += [("custom", p) for p in suite_targets("custom", 0)]
    if args.suite in ("humaneval", "all"):
        pool = suite_targets("humaneval", args.min_mutants)
        if args.sample and args.sample < len(pool):
            # seeded shuffle, then the first N: samples are nested, so --sample 20
            # is a subset of --sample 40 with the same seed (lets a smaller run with
            # a second model share its targets with the main run)
            order = list(pool)
            random.Random(args.seed).shuffle(order)
            pool = sorted(order[: args.sample])
        chosen += [("humaneval", p) for p in pool]
        if args.with_renamed:
            for p in pool:
                twin = SUITES["humaneval_renamed"] / f"hr{p.stem[2:5]}_renamed.py"
                if twin.exists():
                    chosen.append(("humaneval_renamed", twin))
    return chosen


# --------------------------------------------------------------------------
def selftest() -> None:
    target = SUITES["custom"] / "triangle.py"
    suite = (ROOT / "examples" / "test_triangle_handwritten.py").read_text(encoding="utf-8")
    print("Running mutation analysis on targets/triangle.py with a weak hand-written suite...")
    report = analyze(target, suite)
    print(f"\nMutants: {report.total}   killed: {report.killed + report.timeouts}   "
          f"survived: {len(report.survivors)}   mutation score: {report.score:.1%}   "
          f"({report.seconds:.1f}s)")
    print("Survivor diagnosis:", report.diagnosis_counts())
    for s in report.survivors:
        print(f"  line {s['line']:>3} {s['operator']}  {s['diagnosis']:<22} {s['description']}")
    print("\nSelf-test OK. The mutation engine works on this machine.")


def main() -> None:
    p = argparse.ArgumentParser(description="Mutation-guided LLM unit-test generation")
    p.add_argument("--selftest", action="store_true", help="test the mutation engine (no LLM)")
    p.add_argument("--check-llm", action="store_true", help="send one short prompt to the LLM")
    p.add_argument("--list-models", action="store_true", help="list available model names")
    p.add_argument("--plan", action="store_true", help="print the plan and call budget, then exit")
    p.add_argument("--suite", choices=["custom", "humaneval", "all"], default="custom",
                   help="custom = 8 hand-written targets, humaneval = OpenAI HumanEval, all = both")
    p.add_argument("--sample", type=int, default=None,
                   help="random sample of N HumanEval targets (reproducible with --seed)")
    p.add_argument("--seed", type=int, default=565, help="seed for --sample")
    p.add_argument("--min-mutants", type=int, default=10,
                   help="skip HumanEval targets with fewer mutants (default 10)")
    p.add_argument("--targets", nargs="*", help="explicit target names (overrides --suite)")
    p.add_argument("--repeats", type=int, default=1, help="independent repetitions of every run")
    p.add_argument("--mode", choices=["mutation", "coverage", "blind", "both", "all"], default="mutation",
                   help="both = mutation + blind; all = mutation + coverage + blind")
    p.add_argument("--provider", choices=["gemini", "ollama", "openai"], help="override LLM_PROVIDER from .env")
    p.add_argument("--model", help="override the model name from .env")
    p.add_argument("--with-renamed", action="store_true",
                   help="also run the renamed (contamination-check) twin of every sampled HumanEval target")
    p.add_argument("--iterations", type=int, default=4, help="feedback rounds after iteration 0")
    p.add_argument("--survivors-per-prompt", type=int, default=10)
    p.add_argument("--workers", type=int, default=None, help="parallel mutant runs (default: CPUs, max 8)")
    p.add_argument("--no-cache", action="store_true", help="ignore cached LLM replies")
    p.add_argument("--resume", metavar="RUN_ID", help="continue an earlier run in results/RUN_ID")
    p.add_argument("--export-name", metavar="NAME",
                   help="when the run finishes, export figures/tables/numbers to paper/results/NAME (letters only)")
    args = p.parse_args()

    if args.selftest:
        return selftest()

    # ---------------- resume: restore the original settings ----------------
    previous = []
    if args.resume:
        run_dir = RESULTS_DIR / args.resume
        data = json.loads((run_dir / "summary.json").read_text(encoding="utf-8"))
        cfg = data["config"]
        previous = data["results"]
        run_id = args.resume
        if "target_paths" in cfg:
            targets = [(s, ROOT / t) for s, t in cfg["target_paths"]]
        else:  # run made by an older version of this tool
            targets = [next((s, d / f"{n}.py") for s, d in SUITES.items() if (d / f"{n}.py").exists())
                       for n in cfg["targets"]]
            cfg.setdefault("survivors_per_prompt", 10)
        modes, args.iterations = cfg["modes"], cfg["iterations"]
        args.repeats = max(args.repeats, cfg.get("repeats", 1))
        args.survivors_per_prompt = cfg.get("survivors_per_prompt", args.survivors_per_prompt)
    else:
        targets = select_targets(args)
        modes = {"both": ["mutation", "blind"], "all": ["mutation", "coverage", "blind"]}.get(args.mode, [args.mode])
        run_id = dt.datetime.now().strftime("%Y%m%d_%H%M%S")
        run_dir = RESULTS_DIR / run_id

    n_custom = sum(s == "custom" for s, _ in targets)
    n_ren = sum(s == "humaneval_renamed" for s, _ in targets)
    calls = len(targets) * args.repeats * (1 + args.iterations * len(modes))
    plan = (f"Targets: {len(targets)} ({n_custom} hand-written, {len(targets) - n_custom - n_ren} HumanEval, "
            f"{n_ren} renamed HumanEval)  "
            f"x repeats: {args.repeats}  x modes: {', '.join(modes)}  x iterations: {args.iterations}\n"
            f"Upper bound on LLM calls: ~{calls} (fewer when targets reach 100% early; cached replies are free)")
    if args.plan:
        print(plan)
        print("Targets:", ", ".join(t.stem for _, t in targets))
        return

    try:
        if args.resume and not (args.provider or args.model):
            prov, _, mdl = cfg.get("model", "").partition(":")
            args.provider, args.model = (prov or None), (mdl or None)
        llm = LLMClient(use_cache=not args.no_cache, provider=args.provider, model=args.model)
        if args.list_models:
            print("\n".join(llm.list_models()))
            return
        if args.check_llm:
            r = llm.generate("Reply with exactly: OK", cache_tag=dt.datetime.now().isoformat())
            print(f"{llm.label} replied: {r.text.strip()!r}  "
                  f"(tokens in/out: {r.input_tokens}/{r.output_tokens}, {r.seconds:.1f}s)")
            return
    except LLMError as e:
        sys.exit(f"LLM error: {e}")

    from src.iteration_engine import IterationEngine

    config = {"run_id": run_id, "model": llm.label, "suite": args.suite,
              "targets": [t.stem for _, t in targets],
              "target_paths": [[s, str(t.relative_to(ROOT))] for s, t in targets],
              "modes": modes, "iterations": args.iterations, "repeats": args.repeats,
              "survivors_per_prompt": args.survivors_per_prompt,
              "sample": args.sample, "seed": args.seed, "min_mutants": args.min_mutants,
              "export_name": args.export_name or (cfg.get("export_name") if args.resume else None)}
    print(f"Run {run_id}  model={llm.label}\n{plan}\n")

    # Jobs from earlier versions in which a fully rejected reply was replayed
    # from the cache in the next iteration (identical prompt): run them again.
    stuck = [r for r in previous if r.get("cache_scheme", 1) < 2
             and any(h.get("reply_rejected") for h in r["history"][1:-1])]
    if stuck:
        print("Re-running jobs affected by the cache-replay bug of the previous version:")
        for r in stuck:
            print(f"  {r['target']} ({r['mode']}, repeat {r.get('repeat', 1)})")
        print()
    results = [r for r in previous if r not in stuck]
    done = {(r["target"], r["mode"], r.get("repeat", 1)) for r in results}
    engines = {m: IterationEngine(llm, max_iterations=args.iterations, mode=m,
                                  survivors_per_prompt=args.survivors_per_prompt, workers=args.workers)
               for m in modes}
    total_jobs = len(targets) * args.repeats * len(modes)
    try:
        # repeat -> target -> mode, so an interrupted run still has complete pairs
        for rep in range(1, args.repeats + 1):
            for suite, target in targets:
                for mode in modes:
                    if (target.stem, mode, rep) in done:
                        continue
                    print(f"--- [{len(done) + 1}/{total_jobs}] repeat {rep}: {target.stem} ({mode})")
                    out = GENERATED_DIR / run_id / mode / f"rep{rep}" / target.stem
                    results.append(engines[mode].run(target, out, repeat=rep, suite_name=suite))
                    done.add((target.stem, mode, rep))
                    write_reports(results, run_dir, config)      # save after every job
    except QuotaExhausted as e:
        write_reports(results, run_dir, config)
        sys.exit(f"\n{e}\nCompleted {len(done)}/{total_jobs} jobs. Resume with:\n"
                 f"  python run_experiment.py --resume {run_id}")
    except LLMError as e:
        write_reports(results, run_dir, config)
        sys.exit(f"\nLLM error: {e}\nCompleted {len(done)}/{total_jobs} jobs. Resume with:\n"
                 f"  python run_experiment.py --resume {run_id}")
    except KeyboardInterrupt:
        write_reports(results, run_dir, config)
        sys.exit(f"\nStopped. Resume with:  python run_experiment.py --resume {run_id}")
    except Exception:
        import traceback
        traceback.print_exc()
        write_reports(results, run_dir, config)
        sys.exit(f"\nUnexpected error (details above). Finished work is saved "
                 f"({len(done)}/{total_jobs} jobs). Resume with:\n  python run_experiment.py --resume {run_id}")

    # ---------------- human baseline for HumanEval targets ----------------
    he = [t for s, t in targets if s in ("humaneval", "humaneval_renamed")]
    if he:
        from src.human_baseline import human_baseline
        print("\nMeasuring the mutation score of HumanEval's own tests (human baseline)...")
        hb = human_baseline(he, workers=args.workers)
        (run_dir / "human_baseline.json").write_text(json.dumps(hb, indent=1), encoding="utf-8")

    write_reports(results, run_dir, config)
    try:
        from src.figures import make_all
        make_all(run_dir)
        print(f"\nFigures (PDF + PNG): {run_dir / 'figures'}")
        print(f"Statistics: {run_dir / 'stats_summary.txt'}")
        print(f"All tables and figures in one file: {run_dir / 'report.pdf'}")
        export_name = args.export_name or config.get("export_name")
        if export_name:
            from src.latex_export import export
            out = export(run_dir, export_name)
            print(f"Exported for LaTeX: {out}  (labels and macros: {out / 'LABELS.txt'})")
    except ImportError:
        print("\n(Install matplotlib for figures: python -m pip install matplotlib, then: python make_figures.py)")
    print(f"\nResults: {run_dir}")


if __name__ == "__main__":
    main()
