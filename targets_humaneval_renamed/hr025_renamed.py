"""HumanEval/25 (renamed variant of factorize)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""
from typing import List

def solve(arg1: int) -> List[int]:
    """ Return list of prime factors of given integer in the order from smallest to largest.
    Each of the factors should be listed number of times corresponding to how many times it appeares in factorization.
    Input number should be equal to the product of all factors
    >>> solve(8)
    [2, 2, 2]
    >>> solve(25)
    [5, 5]
    >>> solve(70)
    [2, 5, 7]
    """
    import math
    v1 = []
    v2 = 2
    while v2 <= int(math.sqrt(arg1) + 1):
        if arg1 % v2 == 0:
            v1.append(v2)
            arg1 //= v2
        else:
            v2 += 1
    if arg1 > 1:
        v1.append(arg1)
    return v1
