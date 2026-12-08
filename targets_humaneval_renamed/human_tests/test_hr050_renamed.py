"""Original HumanEval tests for HumanEval/50, applied to the renamed variant."""
from hr050_renamed import *  # noqa: F401,F403
from hr050_renamed import solve as candidate



METADATA = {}


def check(candidate):
    from random import randint, choice
    import copy
    import string

    letters = string.ascii_lowercase
    for _ in range(100):
        str = ''.join(choice(letters) for i in range(randint(10, 20)))
        encoded_str = encode_shift(str)
        assert candidate(copy.deepcopy(encoded_str)) == str



def test_humaneval_check():
    check(candidate)
