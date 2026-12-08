"""HumanEval/73 (renamed variant of smallest_change)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Given an array arg1 of integers, find the minimum number of elements that
    need to be changed to make the array palindromic. A palindromic array is an array that
    is read the same backwards and forwards. In one change, you can change one element to any other element.

    For example:
    solve([1,2,3,5,4,7,9,6]) == 4
    solve([1, 2, 3, 4, 3, 2, 2]) == 1
    solve([1, 2, 3, 2, 1]) == 0
    """
    v1 = 0
    for v2 in range(len(arg1) // 2):
        if arg1[v2] != arg1[len(arg1) - v2 - 1]:
            v1 += 1
    return v1
