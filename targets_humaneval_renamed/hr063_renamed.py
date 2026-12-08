"""HumanEval/63 (renamed variant of fibfib)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: int):
    """The FibFib number sequence is a sequence similar to the Fibbonacci sequnece that's defined as follows:
    solve(0) == 0
    solve(1) == 0
    solve(2) == 1
    solve(arg1) == solve(arg1-1) + solve(arg1-2) + solve(arg1-3).
    Please write a function to efficiently compute the arg1-th element of the solve number sequence.
    >>> solve(1)
    0
    >>> solve(5)
    4
    >>> solve(8)
    24
    """
    if arg1 == 0:
        return 0
    if arg1 == 1:
        return 0
    if arg1 == 2:
        return 1
    return solve(arg1 - 1) + solve(arg1 - 2) + solve(arg1 - 3)
