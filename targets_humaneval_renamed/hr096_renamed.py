"""HumanEval/96 (renamed variant of count_up_to)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """Implement a function that takes an non-negative integer and returns an array of the first arg1
    integers that are prime numbers and less than arg1.
    for example:
    solve(5) => [2,3]
    solve(11) => [2,3,5,7]
    solve(0) => []
    solve(20) => [2,3,5,7,11,13,17,19]
    solve(1) => []
    solve(18) => [2,3,5,7,11,13,17]
    """
    v1 = []
    for v2 in range(2, arg1):
        v3 = True
        for v4 in range(2, v2):
            if v2 % v4 == 0:
                v3 = False
                break
        if v3:
            v1.append(v2)
    return v1
