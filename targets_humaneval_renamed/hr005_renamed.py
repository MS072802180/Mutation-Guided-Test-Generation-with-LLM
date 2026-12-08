"""HumanEval/5 (renamed variant of intersperse)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""
from typing import List

def solve(arg1: List[int], arg2: int) -> List[int]:
    """ Insert a number 'arg2' between every two consecutive elements of input list `arg1'
    >>> solve([], 4)
    []
    >>> solve([1, 2, 3], 4)
    [1, 4, 2, 4, 3]
    """
    if not arg1:
        return []
    v1 = []
    for v2 in arg1[:-1]:
        v1.append(v2)
        v1.append(arg2)
    v1.append(arg1[-1])
    return v1
