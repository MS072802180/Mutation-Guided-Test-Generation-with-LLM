"""HumanEval/26 (renamed variant of remove_duplicates)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""
from typing import List

def solve(arg1: List[int]) -> List[int]:
    """ From a list of integers, remove all elements that occur more than once.
    Keep order of elements left the same as in the input.
    >>> solve([1, 2, 3, 2, 4])
    [1, 3, 4]
    """
    import collections
    v1 = collections.Counter(arg1)
    return [v2 for v2 in arg1 if v1[v2] <= 1]
