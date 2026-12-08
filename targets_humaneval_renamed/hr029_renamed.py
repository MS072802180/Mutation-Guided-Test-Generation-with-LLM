"""HumanEval/29 (renamed variant of filter_by_prefix)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""
from typing import List

def solve(arg1: List[str], arg2: str) -> List[str]:
    """ Filter an input list of arg1 only for ones that start with a given arg2.
    >>> solve([], 'a')
    []
    >>> solve(['abc', 'bcd', 'cde', 'array'], 'a')
    ['abc', 'array']
    """
    return [v1 for v1 in arg1 if v1.startswith(arg2)]
