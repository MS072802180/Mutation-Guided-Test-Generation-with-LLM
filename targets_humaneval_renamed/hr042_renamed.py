"""HumanEval/42 (renamed variant of incr_list)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: list):
    """Return list with elements incremented by 1.
    >>> solve([1, 2, 3])
    [2, 3, 4]
    >>> solve([5, 3, 5, 2, 3, 3, 9, 0, 123])
    [6, 4, 6, 3, 4, 4, 10, 1, 124]
    """
    return [v1 + 1 for v1 in arg1]
