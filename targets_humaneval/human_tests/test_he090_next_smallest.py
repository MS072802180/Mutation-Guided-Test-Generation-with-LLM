"""Original HumanEval tests for HumanEval/90 (OpenAI, MIT License), wrapped for pytest."""
from he090_next_smallest import *  # noqa: F401,F403  (some checks use helper functions)
from he090_next_smallest import next_smallest as candidate

def check(candidate):

    # Check some simple cases
    assert candidate([1, 2, 3, 4, 5]) == 2
    assert candidate([5, 1, 4, 3, 2]) == 2
    assert candidate([]) == None
    assert candidate([1, 1]) == None
    assert candidate([1,1,1,1,0]) == 1
    assert candidate([1, 0**0]) == None
    assert candidate([-35, 34, 12, -45]) == -35

    # Check some edge cases that are easy to work out by hand.
    assert True



def test_humaneval_check():
    check(candidate)
