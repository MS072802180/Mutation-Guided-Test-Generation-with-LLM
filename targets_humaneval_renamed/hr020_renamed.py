"""HumanEval/20 (renamed variant of find_closest_elements)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""
from typing import List, Tuple

def solve(arg1: List[float]) -> Tuple[float, float]:
    """ From a supplied list of arg1 (of length at least two) select and return two that are the closest to each
    other and return them in order (smaller number, larger number).
    >>> solve([1.0, 2.0, 3.0, 4.0, 5.0, 2.2])
    (2.0, 2.2)
    >>> solve([1.0, 2.0, 3.0, 4.0, 5.0, 2.0])
    (2.0, 2.0)
    """
    v1 = None
    v2 = None
    for v3, v4 in enumerate(arg1):
        for v5, v6 in enumerate(arg1):
            if v3 != v5:
                if v2 is None:
                    v2 = abs(v4 - v6)
                    v1 = tuple(sorted([v4, v6]))
                else:
                    v7 = abs(v4 - v6)
                    if v7 < v2:
                        v2 = v7
                        v1 = tuple(sorted([v4, v6]))
    return v1
