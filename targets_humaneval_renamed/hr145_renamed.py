"""HumanEval/145 (renamed variant of order_by_points)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Write a function which sorts the given list of integers
    in ascending order according to the sum of their digits.
    Note: if there are several items with similar sum of their digits,
    order them based on their index in original list.

    For example:
    >>> solve([1, 11, -1, -11, -12]) == [-1, -11, 1, -12, 11]
    >>> solve([]) == []
    """

    def v2(v1):
        v3 = 1
        if v1 < 0:
            v1, v3 = (-1 * v1, -1)
        v1 = [int(v4) for v4 in str(v1)]
        v1[0] = v1[0] * v3
        return sum(v1)
    return sorted(arg1, key=v2)
