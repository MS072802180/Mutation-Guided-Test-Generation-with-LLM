"""HumanEval/133 (renamed variant of sum_squares)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """You are given a list of numbers.
    You need to return the sum of v1 numbers in the given list,
    round each element in the list to the upper int(Ceiling) first.
    Examples:
    For arg1 = [1,2,3] the output should be 14
    For arg1 = [1,4,9] the output should be 98
    For arg1 = [1,3,5,7] the output should be 84
    For arg1 = [1.4,4.2,0] the output should be 29
    For arg1 = [-2.4,1,1] the output should be 6
    

    """
    import math
    v1 = 0
    for v2 in arg1:
        v1 += math.ceil(v2) ** 2
    return v1
