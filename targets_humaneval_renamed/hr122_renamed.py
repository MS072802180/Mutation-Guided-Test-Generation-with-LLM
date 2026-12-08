"""HumanEval/122 (renamed variant of add_elements)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2):
    """
    Given a non-empty array of integers arg1 and an integer arg2, return
    the sum of the elements with at most two digits from the first arg2 elements of arg1.

    Example:

        Input: arg1 = [111,21,3,4000,5,6,7,8,9], arg2 = 4
        Output: 24 # sum of 21 + 3

    Constraints:
        1. 1 <= len(arg1) <= 100
        2. 1 <= arg2 <= len(arg1)
    """
    return sum((v1 for v1 in arg1[:arg2] if len(str(v1)) <= 2))
