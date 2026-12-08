"""HumanEval/139 (renamed variant of special_factorial)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """The Brazilian factorial is defined as:
    brazilian_factorial(arg1) = arg1! * (arg1-1)! * (arg1-2)! * ... * 1!
    where arg1 > 0

    For example:
    >>> solve(4)
    288

    The function will receive an integer as input and should return the special
    factorial of this integer.
    """
    v1 = 1
    v2 = 1
    for v3 in range(1, arg1 + 1):
        v1 *= v3
        v2 *= v1
    return v2
