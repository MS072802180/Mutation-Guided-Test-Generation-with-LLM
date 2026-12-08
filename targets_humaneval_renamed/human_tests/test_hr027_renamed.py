"""Original HumanEval tests for HumanEval/27, applied to the renamed variant."""
from hr027_renamed import *  # noqa: F401,F403
from hr027_renamed import solve as candidate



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
