"""HumanEval/99 (renamed variant of closest_integer)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Create a function that takes a arg1 (string) representing a number
    and returns the closest integer to it. If the number is equidistant
    from two integers, round it away from zero.

    Examples
    >>> solve("10")
    10
    >>> solve("15.3")
    15

    Note:
    Rounding away from zero means that if the given number is equidistant
    from two integers, the one you should return is the one that is the
    farthest from zero. For example solve("14.5") should
    return 15 and solve("-14.5") should return -15.
    """
    from math import floor, ceil
    if arg1.count('.') == 1:
        while arg1[-1] == '0':
            arg1 = arg1[:-1]
    v1 = float(arg1)
    if arg1[-2:] == '.5':
        if v1 > 0:
            v2 = ceil(v1)
        else:
            v2 = floor(v1)
    elif len(arg1) > 0:
        v2 = int(round(v1))
    else:
        v2 = 0
    return v2
