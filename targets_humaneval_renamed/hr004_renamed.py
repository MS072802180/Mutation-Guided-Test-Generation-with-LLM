"""HumanEval/4 (renamed variant of mean_absolute_deviation)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""
from typing import List

def solve(arg1: List[float]) -> float:
    """ For a given list of input arg1, calculate Mean Absolute Deviation
    around the v1 of this dataset.
    Mean Absolute Deviation is the average absolute difference between each
    element and a centerpoint (v1 in this case):
    MAD = average | x - x_mean |
    >>> solve([1.0, 2.0, 3.0, 4.0])
    1.0
    """
    v1 = sum(arg1) / len(arg1)
    return sum((abs(v2 - v1) for v2 in arg1)) / len(arg1)
