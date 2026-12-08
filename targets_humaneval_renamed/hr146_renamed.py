"""HumanEval/146 (renamed variant of specialFilter)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """Write a function that takes an array of numbers as input and returns 
    the number of elements in the array that are greater than 10 and both 
    first and last digits of a number are odd (1, 3, 5, 7, 9).
    For example:
    solve([15, -73, 14, -15]) => 1 
    solve([33, -2, -3, 45, 21, 109]) => 2
    """
    v1 = 0
    for v2 in arg1:
        if v2 > 10:
            v3 = (1, 3, 5, 7, 9)
            v4 = str(v2)
            if int(v4[0]) in v3 and int(v4[-1]) in v3:
                v1 += 1
    return v1
