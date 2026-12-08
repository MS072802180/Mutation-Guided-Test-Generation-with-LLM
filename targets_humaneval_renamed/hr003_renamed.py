"""HumanEval/3 (renamed variant of below_zero)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""
from typing import List

def solve(arg1: List[int]) -> bool:
    """ You're given a list of deposit and withdrawal arg1 on a bank account that starts with
    zero v1. Your task is to detect if at any point the v1 of account fallls below zero, and
    at that point function should return True. Otherwise it should return False.
    >>> solve([1, 2, 3])
    False
    >>> solve([1, 2, -4, 5])
    True
    """
    v1 = 0
    for v2 in arg1:
        v1 += v2
        if v1 < 0:
            return True
    return False
