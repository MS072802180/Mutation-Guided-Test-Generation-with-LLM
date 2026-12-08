"""HumanEval/22 (renamed variant of filter_integers)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""
from typing import List, Any

def solve(arg1: List[Any]) -> List[int]:
    """ Filter given list of any python arg1 only for integers
    >>> solve(['a', 3.14, 5])
    [5]
    >>> solve([1, 2, 3, 'abc', {}, []])
    [1, 2, 3]
    """
    return [v1 for v1 in arg1 if isinstance(v1, int)]
