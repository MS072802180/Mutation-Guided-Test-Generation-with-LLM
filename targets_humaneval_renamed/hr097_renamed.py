"""HumanEval/97 (renamed variant of multiply)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2):
    """Complete the function that takes two integers and returns 
    the product of their unit digits.
    Assume the input is always valid.
    Examples:
    solve(148, 412) should return 16.
    solve(19, 28) should return 72.
    solve(2020, 1851) should return 0.
    solve(14,-15) should return 20.
    """
    return abs(arg1 % 10) * abs(arg2 % 10)
