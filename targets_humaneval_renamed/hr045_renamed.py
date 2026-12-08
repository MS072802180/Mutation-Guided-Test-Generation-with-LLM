"""HumanEval/45 (renamed variant of triangle_area)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2):
    """Given length of arg1 side and high return area for arg1 triangle.
    >>> solve(5, 3)
    7.5
    """
    return arg1 * arg2 / 2.0
