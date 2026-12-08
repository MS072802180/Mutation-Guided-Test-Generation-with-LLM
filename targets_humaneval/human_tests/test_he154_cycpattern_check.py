"""Original HumanEval tests for HumanEval/154 (OpenAI, MIT License), wrapped for pytest."""
from he154_cycpattern_check import *  # noqa: F401,F403  (some checks use helper functions)
from he154_cycpattern_check import cycpattern_check as candidate

def check(candidate):

    # Check some simple cases
    #assert True, "This prints if this assert fails 1 (good for debugging!)"

    # Check some edge cases that are easy to work out by hand.
    #assert True, "This prints if this assert fails 2 (also good for debugging!)"
    assert  candidate("xyzw","xyw") == False , "test #0"
    assert  candidate("yello","ell") == True , "test #1"
    assert  candidate("whattup","ptut") == False , "test #2"
    assert  candidate("efef","fee") == True , "test #3"
    assert  candidate("abab","aabb") == False , "test #4"
    assert  candidate("winemtt","tinem") == True , "test #5"



def test_humaneval_check():
    check(candidate)
