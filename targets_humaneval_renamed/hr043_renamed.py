"""HumanEval/43 (renamed variant of pairs_sum_to_zero)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    solve takes a list of integers as an input.
    it returns True if there are two distinct elements in the list that
    sum to zero, and False otherwise.
    >>> solve([1, 3, 5, 0])
    False
    >>> solve([1, 3, -2, 1])
    False
    >>> solve([1, 2, 3, 7])
    False
    >>> solve([2, 4, -5, 3, 5, 7])
    True
    >>> solve([1])
    False
    """
    for v1, v2 in enumerate(arg1):
        for v3 in range(v1 + 1, len(arg1)):
            if v2 + arg1[v3] == 0:
                return True
    return False
