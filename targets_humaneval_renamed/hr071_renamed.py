"""HumanEval/71 (renamed variant of triangle_area)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2, arg3):
    """
    Given the lengths of the three sides of arg1 triangle. Return the v2 of
    the triangle rounded to 2 decimal points if the three sides form arg1 valid triangle. 
    Otherwise return -1
    Three sides make arg1 valid triangle when the sum of any two sides is greater 
    than the third side.
    Example:
    solve(3, 4, 5) == 6.00
    solve(1, 2, 10) == -1
    """
    if arg1 + arg2 <= arg3 or arg1 + arg3 <= arg2 or arg2 + arg3 <= arg1:
        return -1
    v1 = (arg1 + arg2 + arg3) / 2
    v2 = (v1 * (v1 - arg1) * (v1 - arg2) * (v1 - arg3)) ** 0.5
    v2 = round(v2, 2)
    return v2
