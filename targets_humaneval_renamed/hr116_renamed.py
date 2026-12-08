"""HumanEval/116 (renamed variant of sort_array)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    In this Kata, you have to sort an array of non-negative integers according to
    number of ones in their binary representation in ascending order.
    For similar number of ones, sort based on decimal value.

    It must be implemented like this:
    >>> solve([1, 5, 2, 3, 4]) == [1, 2, 3, 4, 5]
    >>> solve([-2, -3, -4, -5, -6]) == [-6, -5, -4, -3, -2]
    >>> solve([1, 0, 2, 3, 4]) [0, 1, 2, 3, 4]
    """
    return sorted(sorted(arg1), key=lambda v1: bin(v1)[2:].count('1'))
