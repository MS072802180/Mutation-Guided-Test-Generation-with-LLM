"""Original HumanEval tests for HumanEval/27 (OpenAI, MIT License), wrapped for pytest."""
from he027_flip_case import *  # noqa: F401,F403  (some checks use helper functions)
from he027_flip_case import flip_case as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert candidate('') == ''
    assert candidate('Hello!') == 'hELLO!'
    assert candidate('These violent delights have violent ends') == 'tHESE VIOLENT DELIGHTS HAVE VIOLENT ENDS'


def test_humaneval_check():
    check(candidate)
