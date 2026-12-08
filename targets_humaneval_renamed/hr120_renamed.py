"""HumanEval/120 (renamed variant of maximum)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2):
    """
    Given an array arg1 of integers and a positive integer arg2, return a sorted list 
    of length arg2 with the solve arg2 numbers in arg1.

    Example 1:

        Input: arg1 = [-3, -4, 5], arg2 = 3
        Output: [-4, -3, 5]

    Example 2:

        Input: arg1 = [4, -4, 4], arg2 = 2
        Output: [4, 4]

    Example 3:

        Input: arg1 = [-3, 2, 1, 2, -1, -2, 1], arg2 = 1
        Output: [2]

    Note:
        1. The length of the array will be in the range of [1, 1000].
        2. The elements in the array will be in the range of [-1000, 1000].
        3. 0 <= arg2 <= len(arg1)
    """
    if arg2 == 0:
        return []
    arg1.sort()
    v1 = arg1[-arg2:]
    return v1
