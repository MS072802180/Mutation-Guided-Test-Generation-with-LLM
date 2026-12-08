"""HumanEval/7 (renamed variant of filter_by_substring)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""
from typing import List

def solve(arg1: List[str], arg2: str) -> List[str]:
    """ Filter an input list of arg1 only for ones that contain given arg2
    >>> solve([], 'a')
    []
    >>> solve(['abc', 'bacd', 'cde', 'array'], 'a')
    ['abc', 'bacd', 'array']
    """
    return [v1 for v1 in arg1 if arg2 in v1]
