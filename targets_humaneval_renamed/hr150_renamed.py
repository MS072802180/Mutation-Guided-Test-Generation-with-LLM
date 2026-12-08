"""HumanEval/150 (renamed variant of x_or_y)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2, arg3):
    """A simple program which should return the value of arg2 if arg1 is 
    a prime number and should return the value of arg3 otherwise.

    Examples:
    for solve(7, 34, 12) == 34
    for solve(15, 8, 5) == 5
    
    """
    if arg1 == 1:
        return arg3
    for v1 in range(2, arg1):
        if arg1 % v1 == 0:
            return arg3
            break
    else:
        return arg2
