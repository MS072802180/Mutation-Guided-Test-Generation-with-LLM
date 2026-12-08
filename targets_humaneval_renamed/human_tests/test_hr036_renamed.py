"""Original HumanEval tests for HumanEval/36, applied to the renamed variant."""
from hr036_renamed import *  # noqa: F401,F403
from hr036_renamed import solve as candidate



METADATA = {}


def check(candidate):
    assert candidate(50) == 0
    assert candidate(78) == 2
    assert candidate(79) == 3
    assert candidate(100) == 3
    assert candidate(200) == 6
    assert candidate(4000) == 192
    assert candidate(10000) == 639
    assert candidate(100000) == 8026



def test_humaneval_check():
    check(candidate)
