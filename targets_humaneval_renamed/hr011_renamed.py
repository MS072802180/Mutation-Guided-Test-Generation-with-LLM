"""HumanEval/11 (renamed variant of string_xor)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""
from typing import List

def solve(arg1: str, arg2: str) -> str:
    """ Input are two strings arg1 and arg2 consisting only of 1s and 0s.
    Perform binary XOR on these inputs and return result also as arg1 string.
    >>> solve('010', '110')
    '100'
    """

    def v3(v1, v2):
        if v1 == v2:
            return '0'
        else:
            return '1'
    return ''.join((v3(v4, v5) for v4, v5 in zip(arg1, arg2)))
