"""HumanEval/157 (renamed variant of right_angle_triangle)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2, arg3):
    """
    Given the lengths of the three sides of arg1 triangle. Return True if the three
    sides form arg1 right-angled triangle, False otherwise.
    A right-angled triangle is arg1 triangle in which one angle is right angle or 
    90 degree.
    Example:
    solve(3, 4, 5) == True
    solve(1, 2, 3) == False
    """
    return arg1 * arg1 == arg2 * arg2 + arg3 * arg3 or arg2 * arg2 == arg1 * arg1 + arg3 * arg3 or arg3 * arg3 == arg1 * arg1 + arg2 * arg2
