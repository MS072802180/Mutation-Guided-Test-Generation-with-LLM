"""HumanEval/69 (renamed variant of search)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    You are given a non-empty list of positive integers. Return the greatest integer that is greater than 
    zero, and has a frequency greater than or equal to the value of the integer itself. 
    The frequency of an integer is the number of times it appears in the list.
    If no such a value exist, return -1.
    Examples:
        solve([4, 1, 2, 2, 3, 1]) == 2
        solve([1, 2, 2, 3, 3, 3, 4, 4, 4]) == 3
        solve([5, 5, 4, 4, 4]) == -1
    """
    v1 = [0] * (max(arg1) + 1)
    for v2 in arg1:
        v1[v2] += 1
    v3 = -1
    for v2 in range(1, len(v1)):
        if v1[v2] >= v2:
            v3 = v2
    return v3
