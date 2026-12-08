"""Original HumanEval tests for HumanEval/104 (OpenAI, MIT License), wrapped for pytest."""
from he104_unique_digits import *  # noqa: F401,F403  (some checks use helper functions)
from he104_unique_digits import unique_digits as candidate

def check(candidate):

    # Check some simple cases
    assert candidate([15, 33, 1422, 1]) == [1, 15, 33]
    assert candidate([152, 323, 1422, 10]) == []
    assert candidate([12345, 2033, 111, 151]) == [111, 151]
    assert candidate([135, 103, 31]) == [31, 135]

    # Check some edge cases that are easy to work out by hand.
    assert True



def test_humaneval_check():
    check(candidate)
