"""HumanEval/39 (renamed variant of prime_fib)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: int):
    """
    solve returns arg1-th number that is a Fibonacci number and it's also prime.
    >>> solve(1)
    2
    >>> solve(2)
    3
    >>> solve(3)
    5
    >>> solve(4)
    13
    >>> solve(5)
    89
    """
    import math

    def v2(v1):
        if v1 < 2:
            return False
        for v4 in range(2, min(int(math.sqrt(v1)) + 1, v1 - 1)):
            if v1 % v4 == 0:
                return False
        return True
    v3 = [0, 1]
    while True:
        v3.append(v3[-1] + v3[-2])
        if v2(v3[-1]):
            arg1 -= 1
        if arg1 == 0:
            return v3[-1]
