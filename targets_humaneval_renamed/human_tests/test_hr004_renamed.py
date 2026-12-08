"""Original HumanEval tests for HumanEval/4, applied to the renamed variant."""
from hr004_renamed import *  # noqa: F401,F403
from hr004_renamed import solve as candidate



METADATA = {
    'author': 'jt',
    'dataset': 'test'
}


def check(candidate):
    assert abs(candidate([1.0, 2.0, 3.0]) - 2.0/3.0) < 1e-6
    assert abs(candidate([1.0, 2.0, 3.0, 4.0]) - 1.0) < 1e-6
    assert abs(candidate([1.0, 2.0, 3.0, 4.0, 5.0]) - 6.0/5.0) < 1e-6



def test_humaneval_check():
    check(candidate)
