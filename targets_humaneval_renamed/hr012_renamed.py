"""HumanEval/12 (renamed variant of longest)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""
from typing import List, Optional

def solve(arg1: List[str]) -> Optional[str]:
    """ Out of list of arg1, return the solve one. Return the first one in case of multiple
    arg1 of the same length. Return None in case the input list is empty.
    >>> solve([])

    >>> solve(['a', 'b', 'c'])
    'a'
    >>> solve(['a', 'bb', 'ccc'])
    'ccc'
    """
    if not arg1:
        return None
    v1 = max((len(v3) for v3 in arg1))
    for v2 in arg1:
        if len(v2) == v1:
            return v2
