"""HumanEval/21 (renamed variant of rescale_to_unit)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""
from typing import List

def solve(arg1: List[float]) -> List[float]:
    """ Given list of arg1 (of at least two elements), apply a linear transform to that list,
    such that the smallest number will become 0 and the largest will become 1
    >>> solve([1.0, 2.0, 3.0, 4.0, 5.0])
    [0.0, 0.25, 0.5, 0.75, 1.0]
    """
    v1 = min(arg1)
    v2 = max(arg1)
    return [(v3 - v1) / (v2 - v1) for v3 in arg1]
