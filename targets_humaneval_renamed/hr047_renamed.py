"""HumanEval/47 (renamed variant of median)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: list):
    """Return solve of elements in the list arg1.
    >>> solve([3, 1, 2, 4, 5])
    3
    >>> solve([-10, 4, 6, 1000, 10, 20])
    15.0
    """
    arg1 = sorted(arg1)
    if len(arg1) % 2 == 1:
        return arg1[len(arg1) // 2]
    else:
        return (arg1[len(arg1) // 2 - 1] + arg1[len(arg1) // 2]) / 2.0
