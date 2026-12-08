"""Original HumanEval tests for HumanEval/41 (OpenAI, MIT License), wrapped for pytest."""
from he041_car_race_collision import *  # noqa: F401,F403  (some checks use helper functions)
from he041_car_race_collision import car_race_collision as candidate



METADATA = {}


def check(candidate):
    assert candidate(2) == 4
    assert candidate(3) == 9
    assert candidate(4) == 16
    assert candidate(8) == 64
    assert candidate(10) == 100



def test_humaneval_check():
    check(candidate)
