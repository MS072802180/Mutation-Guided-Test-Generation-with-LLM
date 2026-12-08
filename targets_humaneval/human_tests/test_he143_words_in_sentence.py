"""Original HumanEval tests for HumanEval/143 (OpenAI, MIT License), wrapped for pytest."""
from he143_words_in_sentence import *  # noqa: F401,F403  (some checks use helper functions)
from he143_words_in_sentence import words_in_sentence as candidate

def check(candidate):

    # Check some simple cases
    assert candidate("This is a test") == "is"
    assert candidate("lets go for swimming") == "go for"
    assert candidate("there is no place available here") == "there is no place"
    assert candidate("Hi I am Hussein") == "Hi am Hussein"
    assert candidate("go for it") == "go for it"

    # Check some edge cases that are easy to work out by hand.
    assert candidate("here") == ""
    assert candidate("here is") == "is"



def test_humaneval_check():
    check(candidate)
