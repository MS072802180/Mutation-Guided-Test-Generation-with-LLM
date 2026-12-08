"""HumanEval/37 (renamed variant of sort_even)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: list):
    """This function takes a list arg1 and returns a list arg1' such that
    arg1' is identical to arg1 in the odd indicies, while its values at the even indicies are equal
    to the values of the even indicies of arg1, but sorted.
    >>> solve([1, 2, 3])
    [1, 2, 3]
    >>> solve([5, 6, 3, 4])
    [3, 6, 5, 4]
    """
    v1 = arg1[::2]
    v2 = arg1[1::2]
    v1.sort()
    v3 = []
    for v4, v5 in zip(v1, v2):
        v3.extend([v4, v5])
    if len(v1) > len(v2):
        v3.append(v1[-1])
    return v3
