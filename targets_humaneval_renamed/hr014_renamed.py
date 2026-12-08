"""HumanEval/14 (renamed variant of all_prefixes)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""
from typing import List

def solve(arg1: str) -> List[str]:
    """ Return list of all prefixes from shortest to longest of the input arg1
    >>> solve('abc')
    ['a', 'ab', 'abc']
    """
    v1 = []
    for v2 in range(len(arg1)):
        v1.append(arg1[:v2 + 1])
    return v1
