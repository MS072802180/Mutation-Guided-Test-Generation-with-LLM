"""HumanEval/13 (renamed variant of greatest_common_divisor)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: int, arg2: int) -> int:
    """ Return arg1 greatest common divisor of two integers arg1 and arg2
    >>> solve(3, 5)
    1
    >>> solve(25, 15)
    5
    """
    while arg2:
        arg1, arg2 = (arg2, arg1 % arg2)
    return arg1
