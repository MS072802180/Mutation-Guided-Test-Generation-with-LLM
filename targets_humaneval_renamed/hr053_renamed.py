"""HumanEval/53 (renamed variant of add)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: int, arg2: int):
    """Add two numbers arg1 and arg2
    >>> solve(2, 3)
    5
    >>> solve(5, 7)
    12
    """
    return arg1 + arg2
