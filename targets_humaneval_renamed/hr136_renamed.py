"""HumanEval/136 (renamed variant of largest_smallest_integers)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Create a function that returns a tuple (a, b), where 'a' is
    the v2 of negative integers, and 'b' is the v1
    of positive integers in a list.
    If there is no negative or positive integers, return them as None.

    Examples:
    solve([2, 4, 1, 3, 5, 7]) == (None, 1)
    solve([]) == (None, None)
    solve([0]) == (None, None)
    """
    v1 = list(filter(lambda v3: v3 < 0, arg1))
    v2 = list(filter(lambda v3: v3 > 0, arg1))
    return (max(v1) if v1 else None, min(v2) if v2 else None)
