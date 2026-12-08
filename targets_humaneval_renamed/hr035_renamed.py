"""HumanEval/35 (renamed variant of max_element)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: list):
    """Return maximum element in the list.
    >>> solve([1, 2, 3])
    3
    >>> solve([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10])
    123
    """
    v1 = arg1[0]
    for v2 in arg1:
        if v2 > v1:
            v1 = v2
    return v1
