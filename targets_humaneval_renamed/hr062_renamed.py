"""HumanEval/62 (renamed variant of derivative)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1: list):
    """ arg1 represent coefficients of a polynomial.
    arg1[0] + arg1[1] * x + arg1[2] * x^2 + ....
     Return solve of this polynomial in the same form.
    >>> solve([3, 1, 2, 4, 5])
    [1, 4, 12, 20]
    >>> solve([1, 2, 3])
    [2, 6]
    """
    return [v1 * v2 for v1, v2 in enumerate(arg1)][1:]
