"""Original HumanEval tests for HumanEval/137, applied to the renamed variant."""
from hr137_renamed import *  # noqa: F401,F403
from hr137_renamed import solve as candidate

def check(candidate):

    # Check some simple cases
    assert candidate(1, 2) == 2
    assert candidate(1, 2.5) == 2.5
    assert candidate(2, 3) == 3
    assert candidate(5, 6) == 6
    assert candidate(1, "2,3") == "2,3"
    assert candidate("5,1", "6") == "6"
    assert candidate("1", "2") == "2"
    assert candidate("1", 1) == None

    # Check some edge cases that are easy to work out by hand.
    assert True



def test_humaneval_check():
    check(candidate)
