"""HumanEval/2 (renamed variant of truncate_number)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: float) -> float:
    """ Given a positive floating point arg1, it can be decomposed into
    and integer part (largest integer smaller than given arg1) and decimals
    (leftover part always smaller than 1).

    Return the decimal part of the arg1.
    >>> solve(3.5)
    0.5
    """
    return arg1 % 1.0
