"""Original HumanEval tests for HumanEval/81 (OpenAI, MIT License), wrapped for pytest."""
from he081_numerical_letter_grade import *  # noqa: F401,F403  (some checks use helper functions)
from he081_numerical_letter_grade import numerical_letter_grade as candidate

def check(candidate):

    # Check some simple cases
    assert candidate([4.0, 3, 1.7, 2, 3.5]) == ['A+', 'B', 'C-', 'C', 'A-']
    assert candidate([1.2]) == ['D+']
    assert candidate([0.5]) == ['D-']
    assert candidate([0.0]) == ['E']
    assert candidate([1, 0.3, 1.5, 2.8, 3.3]) == ['D', 'D-', 'C-', 'B', 'B+']
    assert candidate([0, 0.7]) == ['E', 'D-']

    # Check some edge cases that are easy to work out by hand.
    assert True



def test_humaneval_check():
    check(candidate)
