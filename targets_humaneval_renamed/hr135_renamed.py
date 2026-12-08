"""HumanEval/135 (renamed variant of can_arrange)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """Create a function which returns the largest index of an element which
    is not greater than or equal to the element immediately preceding it. If
    no such element exists then return -1. The given array will not contain
    duplicate values.

    Examples:
    solve([1,2,4,3,5]) = 3
    solve([1,2,3]) = -1
    """
    v1 = -1
    v2 = 1
    while v2 < len(arg1):
        if arg1[v2] < arg1[v2 - 1]:
            v1 = v2
        v2 += 1
    return v1
