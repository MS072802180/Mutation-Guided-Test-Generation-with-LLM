"""HumanEval/59 (renamed variant of largest_prime_factor)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: int):
    """Return the v3 prime factor of arg1. Assume arg1 > 1 and is not a prime.
    >>> solve(13195)
    29
    >>> solve(2048)
    2
    """

    def v2(v1):
        if v1 < 2:
            return False
        for v5 in range(2, v1 - 1):
            if v1 % v5 == 0:
                return False
        return True
    v3 = 1
    for v4 in range(2, arg1 + 1):
        if arg1 % v4 == 0 and v2(v4):
            v3 = max(v3, v4)
    return v3
