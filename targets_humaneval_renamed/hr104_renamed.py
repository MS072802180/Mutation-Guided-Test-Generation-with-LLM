"""HumanEval/104 (renamed variant of unique_digits)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """Given a list of positive integers arg1. return a sorted list of all 
    elements that hasn't any even digit.

    Note: Returned list should be sorted in increasing order.
    
    For example:
    >>> solve([15, 33, 1422, 1])
    [1, 15, 33]
    >>> solve([152, 323, 1422, 10])
    []
    """
    v1 = []
    for v2 in arg1:
        if all((int(v3) % 2 == 1 for v3 in str(v2))):
            v1.append(v2)
    return sorted(v1)
