"""HumanEval/6 (renamed variant of parse_nested_parens)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""
from typing import List

def solve(arg1: str) -> List[int]:
    """ Input to this function is a string represented multiple groups for nested parentheses separated by spaces.
    For each of the group, output the deepest level of nesting of parentheses.
    E.g. (()()) has maximum two levels of nesting while ((())) has three.

    >>> solve('(()()) ((())) () ((())()())')
    [2, 3, 1, 3]
    """

    def v2(v1):
        v3 = 0
        v4 = 0
        for v5 in v1:
            if v5 == '(':
                v3 += 1
                v4 = max(v3, v4)
            else:
                v3 -= 1
        return v4
    return [v2(v6) for v6 in arg1.split(' ') if v6]
