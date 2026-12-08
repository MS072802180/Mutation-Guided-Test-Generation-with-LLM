"""Original HumanEval tests for HumanEval/134 (OpenAI, MIT License), wrapped for pytest."""
from he134_check_if_last_char_is_a_letter import *  # noqa: F401,F403  (some checks use helper functions)
from he134_check_if_last_char_is_a_letter import check_if_last_char_is_a_letter as candidate

def check(candidate):

    # Check some simple cases
    assert candidate("apple") == False
    assert candidate("apple pi e") == True
    assert candidate("eeeee") == False
    assert candidate("A") == True
    assert candidate("Pumpkin pie ") == False
    assert candidate("Pumpkin pie 1") == False
    assert candidate("") == False
    assert candidate("eeeee e ") == False
    assert candidate("apple pie") == False
    assert candidate("apple pi e ") == False

    # Check some edge cases that are easy to work out by hand.
    assert True



def test_humaneval_check():
    check(candidate)
