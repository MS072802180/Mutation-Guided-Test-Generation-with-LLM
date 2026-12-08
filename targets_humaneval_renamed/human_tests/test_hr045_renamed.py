"""Original HumanEval tests for HumanEval/45, applied to the renamed variant."""
from hr045_renamed import *  # noqa: F401,F403
from hr045_renamed import solve as candidate



METADATA = {}


def check(candidate):
    assert candidate(5, 3) == 7.5
    assert candidate(2, 2) == 2.0
    assert candidate(10, 8) == 40.0



def test_humaneval_check():
    check(candidate)
