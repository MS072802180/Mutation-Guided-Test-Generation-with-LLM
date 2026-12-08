"""HumanEval/52 (renamed variant of below_threshold)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: list, arg2: int):
    """Return True if all numbers in the list arg1 are below threshold arg2.
    >>> solve([1, 2, 4, 10], 100)
    True
    >>> solve([1, 20, 4, 10], 5)
    False
    """
    for v1 in arg1:
        if v1 >= arg2:
            return False
    return True
