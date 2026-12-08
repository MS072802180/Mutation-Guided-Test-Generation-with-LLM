"""Original HumanEval tests for HumanEval/67 (OpenAI, MIT License), wrapped for pytest."""
from he067_fruit_distribution import *  # noqa: F401,F403  (some checks use helper functions)
from he067_fruit_distribution import fruit_distribution as candidate

def check(candidate):

    # Check some simple cases
    assert candidate("5 apples and 6 oranges",19) == 8
    assert candidate("5 apples and 6 oranges",21) == 10
    assert candidate("0 apples and 1 oranges",3) == 2
    assert candidate("1 apples and 0 oranges",3) == 2
    assert candidate("2 apples and 3 oranges",100) == 95
    assert candidate("2 apples and 3 oranges",5) == 0
    assert candidate("1 apples and 100 oranges",120) == 19


def test_humaneval_check():
    check(candidate)
