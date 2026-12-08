"""HumanEval/0 (renamed variant of has_close_elements)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""
from typing import List

def solve(arg1: List[float], arg2: float) -> bool:
    """ Check if in given list of arg1, are any two arg1 closer to each other than
    given arg2.
    >>> solve([1.0, 2.0, 3.0], 0.5)
    False
    >>> solve([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3)
    True
    """
    for v1, v2 in enumerate(arg1):
        for v3, v4 in enumerate(arg1):
            if v1 != v3:
                v5 = abs(v2 - v4)
                if v5 < arg2:
                    return True
    return False
