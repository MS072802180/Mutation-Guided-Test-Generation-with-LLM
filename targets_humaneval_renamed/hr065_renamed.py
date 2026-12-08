"""HumanEval/65 (renamed variant of circular_shift)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2):
    """Circular arg2 the digits of the integer arg1, arg2 the digits right by arg2
    and return the result as a string.
    If arg2 > number of digits, return digits reversed.
    >>> solve(12, 1)
    "21"
    >>> solve(12, 2)
    "12"
    """
    v1 = str(arg1)
    if arg2 > len(v1):
        return v1[::-1]
    else:
        return v1[len(v1) - arg2:] + v1[:len(v1) - arg2]
