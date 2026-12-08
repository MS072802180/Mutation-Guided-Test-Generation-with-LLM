"""HumanEval/130 (renamed variant of tri)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """Everyone knows Fibonacci sequence, it was studied deeply by mathematicians in 
    the last couple centuries. However, what people don't know is Tribonacci sequence.
    Tribonacci sequence is defined by the recurrence:
    solve(1) = 3
    solve(arg1) = 1 + arg1 / 2, if arg1 is even.
    solve(arg1) =  solve(arg1 - 1) + solve(arg1 - 2) + solve(arg1 + 1), if arg1 is odd.
    For example:
    solve(2) = 1 + (2 / 2) = 2
    solve(4) = 3
    solve(3) = solve(2) + solve(1) + solve(4)
           = 2 + 3 + 3 = 8 
    You are given a non-negative integer number arg1, you have to a return a list of the 
    first arg1 + 1 numbers of the Tribonacci sequence.
    Examples:
    solve(3) = [1, 3, 2, 8]
    """
    if arg1 == 0:
        return [1]
    v1 = [1, 3]
    for v2 in range(2, arg1 + 1):
        if v2 % 2 == 0:
            v1.append(v2 / 2 + 1)
        else:
            v1.append(v1[v2 - 1] + v1[v2 - 2] + (v2 + 3) / 2)
    return v1
