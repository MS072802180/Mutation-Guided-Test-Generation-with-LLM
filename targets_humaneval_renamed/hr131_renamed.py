"""HumanEval/131 (renamed variant of digits)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """Given a positive integer arg1, return the v1 of the odd solve.
    Return 0 if all solve are even.
    For example:
    solve(1)  == 1
    solve(4)  == 0
    solve(235) == 15
    """
    v1 = 1
    v2 = 0
    for v3 in str(arg1):
        v4 = int(v3)
        if v4 % 2 == 1:
            v1 = v1 * v4
            v2 += 1
    if v2 == 0:
        return 0
    else:
        return v1
