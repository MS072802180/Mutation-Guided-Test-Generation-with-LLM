"""Original HumanEval tests for HumanEval/86 (OpenAI, MIT License), wrapped for pytest."""
from he086_anti_shuffle import *  # noqa: F401,F403  (some checks use helper functions)
from he086_anti_shuffle import anti_shuffle as candidate

def check(candidate):

    # Check some simple cases
    assert candidate('Hi') == 'Hi'
    assert candidate('hello') == 'ehllo'
    assert candidate('number') == 'bemnru'
    assert candidate('abcd') == 'abcd'
    assert candidate('Hello World!!!') == 'Hello !!!Wdlor'
    assert candidate('') == ''
    assert candidate('Hi. My name is Mister Robot. How are you?') == '.Hi My aemn is Meirst .Rboot How aer ?ouy'
    # Check some edge cases that are easy to work out by hand.
    assert True



def test_humaneval_check():
    check(candidate)
