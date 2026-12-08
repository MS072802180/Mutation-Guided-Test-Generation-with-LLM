"""Original HumanEval tests for HumanEval/4 (OpenAI, MIT License), wrapped for pytest."""
from he004_mean_absolute_deviation import *  # noqa: F401,F403  (some checks use helper functions)
from he004_mean_absolute_deviation import mean_absolute_deviation as candidate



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
