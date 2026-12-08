# Mutation-Guided Test Generation with Large Language Models

An open, reproducible framework that asks a large language model (LLM) to write unit tests,
measures them with mutation testing, and feeds the mutants that survive back into the prompt
together with an explanation of **why** each one survived.

The repository also contains the literature survey that motivated this work:
**[SurveyPaper.pdf](SurveyPaper.pdf)**, *Mutation-Guided Test Generation with Large Language
Models: A Systematic Survey*. The survey identified five research gaps; this framework addresses
three of them:

| Survey gap | What the framework does |
|---|---|
| **Gap 2:** shallow analysis of why mutants survive | Diagnoses every surviving mutant by root cause and tells the LLM what is missing |
| **Gap 4:** inconsistent cost reporting | Reports cost in one unit: feedback tokens per additional killed mutant |
| **Gap 5:** the oracle problem | Removes and counts generated tests that fail on the original program (wrong oracles) |

Only one package is required to run experiments (`pytest`); `matplotlib` is used for the figures.
Everything else (LLM calls, mutation, coverage, statistics) uses the Python standard library.

---

## How it works

```
iteration 0:  plain prompt ──► LLM ──► extract + validate on the original code ──► mutation analysis
iteration i:  feedback prompt ──► LLM ──► validate + merge ──► mutation analysis      (i = 1..4)
stop:         every mutant killed, or the iteration limit reached
```

**Validation.** Each new test is run on the original program. A test that fails there asserts a
wrong expected value; it would "kill" every mutant, so it is removed and counted as a
**wrong-oracle test**. Replies with syntax or import errors are rejected, and duplicate test
names are made unique.

**Survivor diagnosis.** For every surviving mutant the suite is run once more on an instrumented
copy of the program that evaluates the original and the mutated expression side by side
(the reach–infect–propagate model):

| Label | Meaning | Hint given to the LLM |
|---|---|---|
| `not_reached` | No test executes the mutated line | Add inputs that reach this line |
| `reached_not_infected` | The line runs, but no input makes the two expressions differ | Use a different input, often an exact boundary value |
| `infected_not_detected` | A value changed, but no assertion caught it | Assert on the final result, state or exception |
| `reached_unmeasured` | The line runs, but infection cannot be measured safely (statement deletion, expressions with calls) | Assert on the effect of this line |

**Three feedback modes** share the same cached iteration 0, so every comparison is paired:

- **mutation**: surviving mutants with their line, change and diagnosis hint;
- **coverage**: lines and branch outcomes never executed (once coverage is 100%, this mode has
  nothing left to report and simply asks for stronger tests);
- **blind**: "write more tests", with no feedback signal (a control for simply re-prompting).

**Mutation engine.** Nine MutPy-style operators (AOR, ROR, LCR, COI, UOD, CRP, ASR, SDL, RVR),
re-implemented because MutPy no longer runs on current Python. Trivial Compiler Equivalence
removes mutants that compile to the same bytecode as the original or as another mutant.
Mutation score = (killed + timed-out mutants) / all mutants.

---

## Results

Four studies, 656 runs, 48 Python programs (8 hand-written, 40 sampled from OpenAI HumanEval),
two LLMs. Full details, statistics and threats to validity are in the accompanying research paper.

| Study | Setup | Key result |
|---|---|---|
| **A** (432 runs) | Gemini 3.5 Flash-Lite, 48 programs × 3 modes × 3 repeats | All modes improved on the first attempt (94.2%). Final scores: mutation 96.1%, coverage 95.6%, blind 95.4%. On the hand-written programs mutation feedback beat blind feedback by 3.0 points (Â12 = 0.73). Mutation-feedback suites scored 3.1 points above HumanEval's human-written tests (Holm p = 0.017). |
| **B** (80 runs) | 40 HumanEval problems and a renamed copy of each | No sign of memorization: originals and renamed copies scored within 0.2 points. |
| **C** (144 runs) | Qwen2.5-Coder 7B (local, via Ollama), design of A with 1 repeat | No score advantage for mutation feedback (mutation 87.8%, coverage 87.7%, blind 89.3%). |
| **D** (60 mutants) | Manual labels vs. the automatic diagnosis | 94.9% agreement, Cohen's κ = 0.90; 18% of the sampled survivors were equivalent mutants. |

With **both** models, mutation feedback roughly halved the number of wrong-oracle tests
(Gemini: 93 vs. 175 with blind feedback; Qwen: 368 vs. 676).

LLM output is non-deterministic and hosted models change over time, so a new run will not
reproduce these numbers exactly.

---

## Setup

**1. Python 3.10 or newer.** On Windows, tick *Add python.exe to PATH* in the installer.

**2. Create a virtual environment and install the requirements** (from the project folder):

Windows (PowerShell):
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```
macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```
If PowerShell refuses to run `Activate.ps1`, run
`Set-ExecutionPolicy -Scope Process Bypass` in that window and try again.

**3. Check the mutation engine (no LLM needed):**
```bash
python run_experiment.py --selftest
python -m pytest
```
The self-test should report 40 mutants and a mutation score of 67.5%.

**4. Choose an LLM.** Copy `.env.example` to `.env` and pick one provider:

- **Gemini** (free tier): `LLM_PROVIDER=gemini`. Create your own key at
  https://aistudio.google.com/apikey.
- **Ollama** (local, free, no key): install from https://ollama.com/download, run
  `ollama pull qwen2.5-coder:7b`, and set `LLM_PROVIDER=ollama`.
- **Any OpenAI-compatible API**: `LLM_PROVIDER=openai` with `OPENAI_BASE_URL` and `OPENAI_MODEL`.

**5. Test the connection:**
```bash
python run_experiment.py --check-llm
```

### Your API key

No API key is included in this repository. You must use your own.

- **Recommended:** leave `GEMINI_API_KEY=` empty. When a run starts, the program asks for the
  key; typing is hidden, and the key is kept in memory for that run only. It is never written to
  disk, to the results, or to the reply cache.
- **Alternatively**, put the key in your local `.env` file. `.env` is listed in `.gitignore`;
  never commit it or paste a key into the code.

### Keeping your data safe

By default, results are written inside the project folder. Set `MG_DATA_DIR` in `.env` to keep
all results, generated tests and cached LLM replies in a separate folder, for example
`MG_DATA_DIR=C:\mg_data`. Re-cloning or replacing the project then never deletes them, and
cached replies make re-runs free.

---

## Reproducing the studies

Check any command first with `--plan`, which lists the targets and the LLM-call budget without
running anything. When a run stops (daily quota, Ctrl+C, crash), continue it with the printed
`--resume <run_id>` command.

**Study A: main comparison** (Gemini)
```bash
python run_experiment.py --suite all --sample 40 --repeats 3 --mode all
```

**Study B: memorization check** (Gemini). The originals reuse Study A's cached replies, so only
the renamed copies need new calls.
```bash
python run_experiment.py --suite humaneval --sample 40 --with-renamed --repeats 1 --mode mutation
```

**Study C: second model** (Ollama)
```bash
python run_experiment.py --suite all --sample 40 --repeats 1 --mode all --provider ollama --model qwen2.5-coder:7b
python compare_runs.py <run_A> <run_C>
```
Local models can be slow; time one target first with `--targets triangle --iterations 1`.
`OLLAMA_NUM_PREDICT` (default 3072) caps the reply length so a runaway reply cannot stall a run.

**Study D: validating the diagnosis**
```bash
python validate_diagnosis.py export --run <run_A>      # writes validation_sheet.csv
# label each row in a spreadsheet (your_label, equivalent), then:
python validate_diagnosis.py score --run <run_A>
```

**Figures and statistics** (no LLM calls):
```bash
python make_figures.py <run_id> [--slides]
```

---

## Command reference

| Command | What it does |
|---|---|
| `python run_experiment.py --targets triangle --iterations 2` | Quick first run (3 LLM calls) |
| `python run_experiment.py --plan <options>` | Show targets and call budget; run nothing |
| `python run_experiment.py --resume <run_id>` | Continue a stopped run |
| `python run_experiment.py --list-models` | Model names your key can use |
| `python make_figures.py <run_id> [--slides] [--export NAME]` | Rebuild figures, tables and statistics |
| `python compare_runs.py <run_A> <run_B>` | Compare runs made with different models |
| `python validate_diagnosis.py export \| score \| show` | Manual validation of the diagnosis |
| `python -m pytest` | Checks of the framework itself |

| Option | Meaning |
|---|---|
| `--mode mutation \| coverage \| blind \| both \| all` | Feedback mode; `both` = mutation + blind, `all` = all three |
| `--suite custom \| humaneval \| all` | Which programs |
| `--sample N` | Random, reproducible subset of N HumanEval problems (`--seed`, default 565); smaller samples are subsets of larger ones |
| `--with-renamed` | Also run the renamed copy of every sampled HumanEval problem |
| `--repeats R` | Independent repetitions of every run |
| `--iterations K` | Feedback rounds after iteration 0 (default 4) |
| `--provider`, `--model` | Override the LLM set in `.env` |
| `--targets a b c` | Explicit target names |
| `--no-cache` | Ignore cached replies |

---

## Target programs

- `targets/`: 8 hand-written programs. Four functions (`triangle`, `next_date`, `commission`,
  `parking_fee`) and four stateful classes (`bank_account`, `bounded_stack`, `lru_cache`,
  `shopping_cart`).
- `targets_humaneval/`: the 164 problems of OpenAI HumanEval, each with its original
  human-written tests in `human_tests/`, used as the human baseline.
- `targets_humaneval_renamed/`: 163 renamed copies (function renamed `solve`, parameters `argN`,
  locals `vN`) that pass the original tests unchanged; used for the memorization check.
  Problem 33 is excluded because its test calls the function by its original name.

To add your own program, put a `.py` file in `targets/` and run it with `--targets <name>`.
The LLM sees the source code, so clear docstrings act as its specification.

---

## Output

Each run writes to `results/<run_id>/` (or under `MG_DATA_DIR`):

| File | Contents |
|---|---|
| `summary.csv` | One row per target and mode: start/final score, tokens, wrong-oracle tests |
| `history.csv` | One row per iteration |
| `survivor_diagnosis.csv` | Final survivors by root cause |
| `stats_summary.txt`, `stats_comparisons.csv`, `per_target_means.csv` | Every statistical test in plain language, and the numbers behind it |
| `report.pdf` | Statistics, tables and figures in one PDF |
| `figures/` | Every figure as vector PDF and PNG |

Generated test suites, raw LLM replies and per-iteration mutation reports are saved in
`tests_generated/<run_id>/<mode>/<target>/`. Cached replies are in `results/.llm_cache/`.

## Statistical method

- **Unit of analysis:** the target program; repeats are averaged first.
- **Omnibus test:** Friedman across the three modes, with Kendall's W.
- **Pairwise tests:** two-sided Wilcoxon signed-rank on paired per-program scores, Holm-corrected
  within each family of comparisons.
- **Effect sizes and intervals:** Vargha–Delaney Â12, rank-biserial r, and 95% bootstrap
  confidence intervals of the mean difference.
- **Agreement:** Cohen's κ for the diagnosis; Wilson intervals for proportions.

## Project layout

| Path | Role |
|---|---|
| `run_experiment.py` | Command-line entry point for all experiments |
| `src/mutator.py` | Mutation operators and Trivial Compiler Equivalence |
| `src/mutation_runner.py` | Runs the suite against each mutant in parallel; diagnoses survivors |
| `src/coverage_runner.py` | Line and branch coverage (standard library) |
| `src/suite_manager.py` | Extracts tests from replies, removes wrong oracles, merges rounds |
| `src/prompt_templates.py` | Initial, mutation, coverage and blind prompts |
| `src/iteration_engine.py` | The feedback loop and per-iteration metrics |
| `src/llm_client.py` | Gemini / Ollama / OpenAI-compatible client with token counting and caching |
| `src/stats.py`, `src/analysis.py` | Statistical tests and per-program aggregation |
| `src/figures.py`, `src/visuals_extra.py`, `src/report.py`, `src/latex_export.py` | Figures, reports and LaTeX tables |
| `src/human_baseline.py` | Mutation score of HumanEval's human-written tests |
| `make_figures.py`, `compare_runs.py`, `validate_diagnosis.py` | Analysis scripts |
| `tests/` | Tests of the framework itself |

## Limitations

- Generated tests are validated against the original program, so the program is assumed correct.
  On buggy code, a correct test that exposes a real fault would be removed as a wrong oracle.
- Infection is not measured for statement deletions or for expressions that contain function
  calls; those survivors receive a less specific hint.
- The subjects are small Python programs tested with pytest.

## Troubleshooting

| Problem | Fix |
|---|---|
| `pytest is not installed` | Activate the virtual environment, then `python -m pip install -r requirements.txt` |
| `GEMINI_API_KEY is missing` | Run from a terminal so the program can ask for the key, or set it in `.env` (named exactly `.env`, not `.env.txt`) |
| `HTTP 404` from Gemini | The model name changed; run `--list-models` and set `GEMINI_MODEL` in `.env` |
| Rate-limit or quota messages | Short limits: the tool waits and retries. Daily quota: it stops and prints a `--resume` command |
| `Cannot reach Ollama` | Start the Ollama app and check that `ollama list` shows the model |
| `ollama` not recognized after installing | Open a new terminal so the updated PATH is loaded |

## Licenses

The HumanEval problems and tests are from OpenAI HumanEval (MIT License); see
`targets_humaneval/LICENSE_HumanEval.txt`.
