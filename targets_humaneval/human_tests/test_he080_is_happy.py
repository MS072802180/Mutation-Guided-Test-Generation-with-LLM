"""Original HumanEval tests for HumanEval/80 (OpenAI, MIT License), wrapped for pytest."""
from he080_is_happy import *  # noqa: F401,F403  (some checks use helper functions)
from he080_is_happy import is_happy as candidate

def check(candidate):

    # Check some simple cases
    assert candidate("a") == False , "a"
    assert candidate("aa") == False , "aa"
    assert candidate("abcd") == True , "abcd"
    assert candidate("aabb") == False , "aabb"
    assert candidate("adb") == True , "adb"
    assert candidate("xyy") == False , "xyy"
    assert candidate("iopaxpoi") == True , "iopaxpoi"
    assert candidate("iopaxioi") == False , "iopaxioi"


def test_humaneval_check():
    check(candidate)
