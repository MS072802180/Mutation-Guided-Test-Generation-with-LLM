"""HumanEval/9 (renamed variant of rolling_max)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""
from typing import List, Tuple

def solve(arg1: List[int]) -> List[int]:
    """ From a given list of integers, generate a list of rolling maximum element found until given moment
    in the sequence.
    >>> solve([1, 2, 3, 2, 3, 4, 2])
    [1, 2, 3, 3, 3, 4, 4]
    """
    v1 = None
    v2 = []
    for v3 in arg1:
        if v1 is None:
            v1 = v3
        else:
            v1 = max(v1, v3)
        v2.append(v1)
    return v2
