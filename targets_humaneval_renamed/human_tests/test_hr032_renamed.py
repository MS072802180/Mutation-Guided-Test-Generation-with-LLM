"""Original HumanEval tests for HumanEval/32, applied to the renamed variant."""
from hr032_renamed import *  # noqa: F401,F403
from hr032_renamed import solve as candidate



METADATA = {}


def check(candidate):
    import math
    import random
    rng = random.Random(42)
    import copy
    for _ in range(100):
        ncoeff = 2 * rng.randint(1, 4)
        coeffs = []
        for _ in range(ncoeff):
            coeff = rng.randint(-10, 10)
            if coeff == 0:
                coeff = 1
            coeffs.append(coeff)
        solution = candidate(copy.deepcopy(coeffs))
        assert math.fabs(poly(coeffs, solution)) < 1e-4



def test_humaneval_check():
    check(candidate)
