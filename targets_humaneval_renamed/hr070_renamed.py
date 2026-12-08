"""HumanEval/70 (renamed variant of strange_sort_list)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Given list of integers, return list in strange order.
    Strange sorting, is when you start with the minimum value,
    then maximum of the remaining integers, then minimum and so on.

    Examples:
    solve([1, 2, 3, 4]) == [1, 4, 2, 3]
    solve([5, 5, 5, 5]) == [5, 5, 5, 5]
    solve([]) == []
    """
    v1, v2 = ([], True)
    while arg1:
        v1.append(min(arg1) if v2 else max(arg1))
        arg1.remove(v1[-1])
        v2 = not v2
    return v1
