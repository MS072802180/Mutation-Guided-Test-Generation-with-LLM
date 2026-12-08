"""HumanEval/128 (renamed variant of prod_signs)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    You are given an array arg1 of integers and you need to return
    sum of magnitudes of integers multiplied by product of all signs
    of each number in the array, represented by 1, -1 or 0.
    Note: return None for empty arg1.

    Example:
    >>> solve([1, 2, 2, -4]) == -9
    >>> solve([0, 1]) == 0
    >>> solve([]) == None
    """
    if not arg1:
        return None
    v1 = 0 if 0 in arg1 else (-1) ** len(list(filter(lambda v3: v3 < 0, arg1)))
    return v1 * sum([abs(v2) for v2 in arg1])
