"""HumanEval/49 (renamed variant of modp)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: int, arg2: int):
    """Return 2^arg1 modulo arg2 (be aware of numerics).
    >>> solve(3, 5)
    3
    >>> solve(1101, 101)
    2
    >>> solve(0, 101)
    1
    >>> solve(3, 11)
    8
    >>> solve(100, 101)
    1
    """
    v1 = 1
    for v2 in range(arg1):
        v1 = 2 * v1 % arg2
    return v1
