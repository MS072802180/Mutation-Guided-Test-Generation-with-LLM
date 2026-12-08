"""HumanEval/163 (renamed variant of generate_integers)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2):
    """
    Given two positive integers arg1 and arg2, return the even digits between arg1
    and arg2, in ascending order.

    For example:
    solve(2, 8) => [2, 4, 6, 8]
    solve(8, 2) => [2, 4, 6, 8]
    solve(10, 14) => []
    """
    v1 = max(2, min(arg1, arg2))
    v2 = min(8, max(arg1, arg2))
    return [v3 for v3 in range(v1, v2 + 1) if v3 % 2 == 0]
