"""HumanEval/23 (renamed variant of strlen)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: str) -> int:
    """ Return length of given arg1
    >>> solve('')
    0
    >>> solve('abc')
    3
    """
    return len(arg1)
