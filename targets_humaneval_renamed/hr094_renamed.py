"""HumanEval/94 (renamed variant of skjkasdkd)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """You are given a list of integers.
    You need to find the largest prime value and return the sum of its digits.

    Examples:
    For arg1 = [0,3,2,1,3,5,7,4,5,5,5,2,181,32,4,32,3,2,32,324,4,3] the output should be 10
    For arg1 = [1,0,1,8,2,4597,2,1,3,40,1,2,1,2,4,2,5,1] the output should be 25
    For arg1 = [1,3,1,32,5107,34,83278,109,163,23,2323,32,30,1,9,3] the output should be 13
    For arg1 = [0,724,32,71,99,32,6,0,5,91,83,0,5,6] the output should be 11
    For arg1 = [0,81,12,3,1,21] the output should be 3
    For arg1 = [0,8,1,2,1,7] the output should be 7
    """

    def v2(v1):
        for v4 in range(2, int(v1 ** 0.5) + 1):
            if v1 % v4 == 0:
                return False
        return True
    v3 = 0
    v4 = 0
    while v4 < len(arg1):
        if arg1[v4] > v3 and v2(arg1[v4]):
            v3 = arg1[v4]
        v4 += 1
    v5 = sum((int(v6) for v6 in str(v3)))
    return v5
