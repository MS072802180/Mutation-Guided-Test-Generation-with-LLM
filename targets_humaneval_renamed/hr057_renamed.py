"""HumanEval/57 (renamed variant of monotonic)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: list):
    """Return True is list elements are monotonically increasing or decreasing.
    >>> solve([1, 2, 4, 20])
    True
    >>> solve([1, 20, 4, 10])
    False
    >>> solve([4, 1, 0, -10])
    True
    """
    if arg1 == sorted(arg1) or arg1 == sorted(arg1, reverse=True):
        return True
    return False
