"""HumanEval/28 (renamed variant of concatenate)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""
from typing import List

def solve(arg1: List[str]) -> str:
    """ Concatenate list of arg1 into a single string
    >>> solve([])
    ''
    >>> solve(['a', 'b', 'c'])
    'abc'
    """
    return ''.join(arg1)
