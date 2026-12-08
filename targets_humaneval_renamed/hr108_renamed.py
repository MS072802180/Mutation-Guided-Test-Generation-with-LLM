"""HumanEval/108 (renamed variant of count_nums)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Write a function solve which takes an array of integers and returns
    the number of elements which has a sum of digits > 0.
    If a number is negative, then its first signed digit will be negative:
    e.g. -123 has signed digits -1, 2, and 3.
    >>> solve([]) == 0
    >>> solve([-1, 11, -11]) == 1
    >>> solve([1, 1, 2]) == 3
    """

    def v2(v1):
        v3 = 1
        if v1 < 0:
            v1, v3 = (-1 * v1, -1)
        v1 = [int(v4) for v4 in str(v1)]
        v1[0] = v1[0] * v3
        return sum(v1)
    return len(list(filter(lambda v5: v5 > 0, [v2(v4) for v4 in arg1])))
