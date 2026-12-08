"""HumanEval/36 (renamed variant of fizz_buzz)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: int):
    """Return the number of times the digit 7 appears in integers less than arg1 which are divisible by 11 or 13.
    >>> solve(50)
    0
    >>> solve(78)
    2
    >>> solve(79)
    3
    """
    v1 = []
    for v2 in range(arg1):
        if v2 % 11 == 0 or v2 % 13 == 0:
            v1.append(v2)
    v3 = ''.join(list(map(str, v1)))
    v4 = 0
    for v5 in v3:
        v4 += v5 == '7'
    return v4
