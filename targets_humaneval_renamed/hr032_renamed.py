"""HumanEval/32 (renamed variant of find_zero)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""
import math

def poly(xs: list, x: float):
    """
    Evaluates polynomial with coefficients xs at point x.
    return xs[0] + xs[1] * x + xs[1] * x^2 + .... xs[n] * x^n
    """
    return sum([coeff * math.pow(x, i) for i, coeff in enumerate(xs)])

def solve(arg1: list):
    """ arg1 are coefficients of a polynomial.
    solve find x such that poly(x) = 0.
    solve returns only only zero point, even if there are many.
    Moreover, solve only takes list arg1 having even number of coefficients
    and largest non zero coefficient as it guarantees
    a solution.
    >>> round(solve([1, 2]), 2) # f(x) = 1 + 2x
    -0.5
    >>> round(solve([-6, 11, -6, 1]), 2) # (x - 1) * (x - 2) * (x - 3) = -6 + 11x - 6x^2 + x^3
    1.0
    """
    v1, v2 = (-1.0, 1.0)
    while poly(arg1, v1) * poly(arg1, v2) > 0:
        v1 *= 2.0
        v2 *= 2.0
    while v2 - v1 > 1e-10:
        v3 = (v1 + v2) / 2.0
        if poly(arg1, v3) * poly(arg1, v1) > 0:
            v1 = v3
        else:
            v2 = v3
    return v1
