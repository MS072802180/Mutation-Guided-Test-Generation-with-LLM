"""HumanEval/1 (renamed variant of separate_paren_groups)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""
from typing import List

def solve(arg1: str) -> List[str]:
    """ Input to this function is a string containing multiple groups of nested parentheses. Your goal is to
    separate those group into separate strings and return the list of those.
    Separate groups are balanced (each open brace is properly closed) and not nested within each other
    Ignore any spaces in the input string.
    >>> solve('( ) (( )) (( )( ))')
    ['()', '(())', '(()())']
    """
    v1 = []
    v2 = []
    v3 = 0
    for v4 in arg1:
        if v4 == '(':
            v3 += 1
            v2.append(v4)
        elif v4 == ')':
            v3 -= 1
            v2.append(v4)
            if v3 == 0:
                v1.append(''.join(v2))
                v2.clear()
    return v1
