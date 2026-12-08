"""HumanEval/114 (renamed variant of minSubArraySum)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Given an array of integers arg1, find the minimum sum of any non-empty sub-array
    of arg1.
    Example
    solve([2, 3, 4, 1, 2, 4]) == 1
    solve([-1, -2, -3]) == -6
    """
    v1 = 0
    v2 = 0
    for v3 in arg1:
        v2 += -v3
        if v2 < 0:
            v2 = 0
        v1 = max(v2, v1)
    if v1 == 0:
        v1 = max((-v5 for v5 in arg1))
    v4 = -v1
    return v4
