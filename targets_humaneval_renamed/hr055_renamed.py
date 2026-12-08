"""HumanEval/55 (renamed variant of fib)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: int):
    """Return arg1-th Fibonacci number.
    >>> solve(10)
    55
    >>> solve(1)
    1
    >>> solve(8)
    21
    """
    if arg1 == 0:
        return 0
    if arg1 == 1:
        return 1
    return solve(arg1 - 1) + solve(arg1 - 2)
