"""
Prompt templates.

INITIAL_PROMPT          iteration 0, identical for every mode (vanilla baseline)
MUTATION_FEEDBACK       survivor-guided prompting (survey Category B), with each
                        survivor's line, change and root-cause hint
COVERAGE_FEEDBACK       coverage-guided prompting: the uncovered lines and branch
                        outcomes are fed back (how most LLM test generators work;
                        AdverTest compares against this). When everything is
                        covered there is no signal left and it asks for stronger tests.
BLIND_FEEDBACK          ablation/control: same loop and budget, but NO mutant
                        information. Comparing it with MUTATION_FEEDBACK shows
                        whether gains come from mutation feedback or just from
                        iterating (the disagreement noted in the survey's RQ3).
"""

INITIAL_PROMPT = """You are an expert Python test engineer.
Write a pytest test suite for the module below.

Requirements:
- Use pytest and the Python standard library only.
- Import what you test with: from {module_name} import ...
- Cover normal cases, boundary values, and error cases (use pytest.raises).
- Assert on exact return values, state, and exception types.
- Each test function must be independent and have a unique name.
- Do NOT write an `if __name__ == "__main__"` block.

--- MODULE {module_name}.py ---
{source_code}
--- END ---

Return ONLY Python code in a single ```python block."""


MUTATION_FEEDBACK = """You are an expert Python test engineer improving a pytest suite.
Mutation testing seeded small faults (mutants) into the module. The mutants
below SURVIVED: every current test still passes when the fault is present.
Write NEW tests that fail on these mutants but pass on the original code.

--- MODULE {module_name}.py ---
{source_code}
--- END ---

--- CURRENT TEST SUITE (all tests pass on the original code) ---
{current_suite}
--- END ---

--- SURVIVING MUTANTS ({shown} of {total_survivors}) ---
{survivors}
--- END ---

Requirements:
- Use pytest and the Python standard library only.
- Import with: from {module_name} import ...
- Every new test must pass on the ORIGINAL code shown above.
- Target the mutants: pick inputs where the original and the mutated code
  give different results, and assert on that result exactly.
- Do not repeat existing tests. Use new, unique test names.

Return ONLY the new tests in a single ```python block."""


BLIND_FEEDBACK = """You are an expert Python test engineer improving a pytest suite.
The current suite may miss faults. Write NEW tests that would detect bugs the
current tests miss.

--- MODULE {module_name}.py ---
{source_code}
--- END ---

--- CURRENT TEST SUITE (all tests pass on the original code) ---
{current_suite}
--- END ---

Requirements:
- Use pytest and the Python standard library only.
- Import with: from {module_name} import ...
- Every new test must pass on the ORIGINAL code shown above.
- Do not repeat existing tests. Use new, unique test names.

Return ONLY the new tests in a single ```python block."""


COVERAGE_FEEDBACK = """You are an expert Python test engineer improving a pytest suite.
Coverage measurement shows which parts of the module the current tests do NOT
exercise. Write NEW tests that cover them.

--- MODULE {module_name}.py ---
{source_code}
--- END ---

--- CURRENT TEST SUITE (all tests pass on the original code) ---
{current_suite}
--- END ---

--- COVERAGE: line {line_cov:.0%}, branch {branch_cov:.0%} ---
{gaps}
--- END ---

Requirements:
- Use pytest and the Python standard library only.
- Import with: from {module_name} import ...
- Every new test must pass on the ORIGINAL code shown above.
- Do not repeat existing tests. Use new, unique test names.

Return ONLY the new tests in a single ```python block."""


def format_coverage_gaps(cov: dict, limit: int = 15) -> str:
    items = [f"Line {u['line']} never executed: {u['code']}" for u in cov["uncovered_lines"]]
    items += [f"Line {b['line']}: condition `{b['condition']}` was {b['missing']}" for b in cov["missing_branches"]]
    if not items:
        return ("Every line and branch is already covered. Coverage gives no further guidance: "
                "write additional tests that would detect bugs the current tests miss.")
    shown = items[:limit]
    more = f"\n(and {len(items) - limit} more)" if len(items) > limit else ""
    return "\n".join(shown) + more


DIAGNOSIS_HINTS = {
    "not_reached": "No current test executes this line. Add inputs that reach it.",
    "reached_not_infected": ("Tests execute this line, but no test input makes the original and "
                             "mutated code differ here. Use a different input, often an exact "
                             "boundary value."),
    "infected_not_detected": ("Some test already produces a different internal value here, but no "
                              "assertion detects it. Assert on the final result, state or exception."),
    "reached_unmeasured": "Tests execute this line but do not detect the change. Assert on its effect.",
    "unknown": "Write a test that distinguishes the original from the mutated code.",
}


def format_survivors(survivors: list[dict]) -> str:
    blocks = []
    for i, s in enumerate(survivors, 1):
        blocks.append(
            f"Mutant {i} [{s['operator']}] line {s['line']}: {s['original_line']}\n"
            f"  change: {s['description']}\n"
            f"  why it survived: {DIAGNOSIS_HINTS.get(s.get('diagnosis', 'unknown'))}")
    return "\n\n".join(blocks)


def pick_survivors(survivors: list[dict], limit: int) -> list[dict]:
    """Choose up to `limit` survivors, spreading across diagnoses and lines so
    one prompt does not fill up with near-identical mutants of one line."""
    by_key: dict = {}
    for s in survivors:
        by_key.setdefault((s.get("diagnosis"), s["line"]), []).append(s)
    picked, rounds = [], list(by_key.values())
    while len(picked) < limit and any(rounds):
        for group in rounds:
            if group and len(picked) < limit:
                picked.append(group.pop(0))
    return sorted(picked, key=lambda s: (s["line"], s["id"]))
