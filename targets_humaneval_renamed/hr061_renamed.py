"""HumanEval/61 (renamed variant of correct_bracketing)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: str):
    """ arg1 is a string of "(" and ")".
    return True if every opening bracket has a corresponding closing bracket.

    >>> solve("(")
    False
    >>> solve("()")
    True
    >>> solve("(()())")
    True
    >>> solve(")(()")
    False
    """
    v1 = 0
    for v2 in arg1:
        if v2 == '(':
            v1 += 1
        else:
            v1 -= 1
        if v1 < 0:
            return False
    return v1 == 0
