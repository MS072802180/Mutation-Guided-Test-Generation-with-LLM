"""HumanEval/24 (renamed variant of largest_divisor)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: int) -> int:
    """ For a given number arg1, find the largest number that divides arg1 evenly, smaller than arg1
    >>> solve(15)
    5
    """
    for v1 in reversed(range(arg1)):
        if arg1 % v1 == 0:
            return v1
