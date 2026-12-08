"""HumanEval/44 (renamed variant of change_base)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: int, arg2: int):
    """Change numerical arg2 of input number arg1 to arg2.
    return string representation after the conversion.
    arg2 numbers are less than 10.
    >>> solve(8, 3)
    '22'
    >>> solve(8, 2)
    '1000'
    >>> solve(7, 2)
    '111'
    """
    v1 = ''
    while arg1 > 0:
        v1 = str(arg1 % arg2) + v1
        arg1 //= arg2
    return v1
