"""HumanEval/88 (renamed variant of sort_array)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Given an arg1 of non-negative integers, return a copy of the given arg1 after sorting,
    you will sort the given arg1 in ascending order if the sum( first index value, last index value) is odd,
    or sort it in descending order if the sum( first index value, last index value) is even.

    Note:
    * don't change the given arg1.

    Examples:
    * solve([]) => []
    * solve([5]) => [5]
    * solve([2, 4, 3, 0, 1, 5]) => [0, 1, 2, 3, 4, 5]
    * solve([2, 4, 3, 0, 1, 5, 6]) => [6, 5, 4, 3, 2, 1, 0]
    """
    return [] if len(arg1) == 0 else sorted(arg1, reverse=(arg1[0] + arg1[-1]) % 2 == 0)
