"""HumanEval/30 (renamed variant of get_positive)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: list):
    """Return only positive numbers in the list.
    >>> solve([-1, 2, -4, 5, 6])
    [2, 5, 6]
    >>> solve([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10])
    [5, 3, 2, 3, 9, 123, 1]
    """
    return [v1 for v1 in arg1 if v1 > 0]
