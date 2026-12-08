"""Original HumanEval tests for HumanEval/59, applied to the renamed variant."""
from hr059_renamed import *  # noqa: F401,F403
from hr059_renamed import solve as candidate



METADATA = {}


def check(candidate):
    assert candidate(15) == 5
    assert candidate(27) == 3
    assert candidate(63) == 7
    assert candidate(330) == 11
    assert candidate(13195) == 29



def test_humaneval_check():
    check(candidate)
