"""HumanEval/60 (renamed variant of sum_to_n)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: int):
    """solve is a function that sums numbers from 1 to arg1.
    >>> solve(30)
    465
    >>> solve(100)
    5050
    >>> solve(5)
    15
    >>> solve(10)
    55
    >>> solve(1)
    1
    """
    return sum(range(arg1 + 1))
