"""HumanEval/8 (renamed variant of sum_product)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""
from typing import List, Tuple

def solve(arg1: List[int]) -> Tuple[int, int]:
    """ For a given list of integers, return a tuple consisting of a sum and a product of all the integers in a list.
    Empty sum should be equal to 0 and empty product should be equal to 1.
    >>> solve([])
    (0, 1)
    >>> solve([1, 2, 3, 4])
    (10, 24)
    """
    v1 = 0
    v2 = 1
    for v3 in arg1:
        v1 += v3
        v2 *= v3
    return (v1, v2)
