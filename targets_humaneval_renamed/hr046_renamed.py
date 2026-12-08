"""HumanEval/46 (renamed variant of fib4)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: int):
    """The Fib4 number sequence is a sequence similar to the Fibbonacci sequnece that's defined as follows:
    solve(0) -> 0
    solve(1) -> 0
    solve(2) -> 2
    solve(3) -> 0
    solve(arg1) -> solve(arg1-1) + solve(arg1-2) + solve(arg1-3) + solve(arg1-4).
    Please write a function to efficiently compute the arg1-th element of the solve number sequence.  Do not use recursion.
    >>> solve(5)
    4
    >>> solve(6)
    8
    >>> solve(7)
    14
    """
    v1 = [0, 0, 2, 0]
    if arg1 < 4:
        return v1[arg1]
    for v2 in range(4, arg1 + 1):
        v1.append(v1[-1] + v1[-2] + v1[-3] + v1[-4])
        v1.pop(0)
    return v1[-1]
