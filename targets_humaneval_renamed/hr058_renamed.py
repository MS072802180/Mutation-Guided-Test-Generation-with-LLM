"""HumanEval/58 (renamed variant of common)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: list, arg2: list):
    """Return sorted unique solve elements for two lists.
    >>> solve([1, 4, 3, 34, 653, 2, 5], [5, 7, 1, 5, 9, 653, 121])
    [1, 5, 653]
    >>> solve([5, 3, 2, 8], [3, 2])
    [2, 3]

    """
    v1 = set()
    for v2 in arg1:
        for v3 in arg2:
            if v2 == v3:
                v1.add(v2)
    return sorted(list(v1))
