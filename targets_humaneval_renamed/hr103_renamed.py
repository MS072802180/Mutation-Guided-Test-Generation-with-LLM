"""HumanEval/103 (renamed variant of rounded_avg)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2):
    """You are given two positive integers arg1 and arg2, and your task is to compute the
    average of the integers from arg1 through arg2 (including arg1 and arg2). 
    Round the answer to the nearest integer and convert that to binary.
    If arg1 is greater than arg2, return -1.
    Example:
    solve(1, 5) => "0b11"
    solve(7, 5) => -1
    solve(10, 20) => "0b1111"
    solve(20, 33) => "0b11010"
    """
    if arg2 < arg1:
        return -1
    v1 = 0
    for v2 in range(arg1, arg2 + 1):
        v1 += v2
    return bin(round(v1 / (arg2 - arg1 + 1)))
