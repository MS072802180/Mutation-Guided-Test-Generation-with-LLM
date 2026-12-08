"""HumanEval/126 (renamed variant of is_sorted)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Given a list of numbers, return whether or not they are sorted
    in ascending order. If list has more than 1 duplicate of the same
    number, return False. Assume no negative numbers and only integers.

    Examples
    solve([5]) ➞ True
    solve([1, 2, 3, 4, 5]) ➞ True
    solve([1, 3, 2, 4, 5]) ➞ False
    solve([1, 2, 3, 4, 5, 6]) ➞ True
    solve([1, 2, 3, 4, 5, 6, 7]) ➞ True
    solve([1, 3, 2, 4, 5, 6, 7]) ➞ False
    solve([1, 2, 2, 3, 3, 4]) ➞ True
    solve([1, 2, 2, 2, 3, 4]) ➞ False
    """
    v1 = dict([(v2, 0) for v2 in arg1])
    for v2 in arg1:
        v1[v2] += 1
    if any((v1[v2] > 2 for v2 in arg1)):
        return False
    if all((arg1[v2 - 1] <= arg1[v2] for v2 in range(1, len(arg1)))):
        return True
    else:
        return False
