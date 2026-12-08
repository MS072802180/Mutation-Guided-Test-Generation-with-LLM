"""HumanEval/106 (renamed variant of f)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """ Implement the function f that takes arg1 as a parameter,
    and returns a list of size arg1, such that the value of the element at index i is the factorial of i if i is even
    or the sum of numbers from 1 to i otherwise.
    i starts from 1.
    the factorial of i is the multiplication of the numbers from 1 to i (1 * 2 * ... * i).
    Example:
    f(5) == [1, 2, 6, 24, 15]
    """
    v1 = []
    for v2 in range(1, arg1 + 1):
        if v2 % 2 == 0:
            v3 = 1
            for v4 in range(1, v2 + 1):
                v3 *= v4
            v1 += [v3]
        else:
            v3 = 0
            for v4 in range(1, v2 + 1):
                v3 += v4
            v1 += [v3]
    return v1
