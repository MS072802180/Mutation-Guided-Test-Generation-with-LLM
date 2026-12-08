"""HumanEval/127 (renamed variant of intersection)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2):
    """You are given two intervals,
    where each interval is a pair of integers. For example, interval = (start, end) = (1, 2).
    The given intervals are closed which means that the interval (start, end)
    includes both start and end.
    For each given interval, it is assumed that its start is less or equal its end.
    Your task is to determine whether the v5 of solve of these two 
    intervals is a prime number.
    Example, the solve of the intervals (1, 3), (2, 4) is (2, 3)
    which its v5 is 1, which not a prime number.
    If the v5 of the solve is a prime number, return "YES",
    otherwise, return "NO".
    If the two intervals don't intersect, return "NO".


    [input/output] samples:
    solve((1, 2), (2, 3)) ==> "NO"
    solve((-1, 1), (0, 4)) ==> "NO"
    solve((-3, -1), (-5, 5)) ==> "YES"
    """

    def v2(v1):
        if v1 == 1 or v1 == 0:
            return False
        if v1 == 2:
            return True
        for v6 in range(2, v1):
            if v1 % v6 == 0:
                return False
        return True
    v3 = max(arg1[0], arg2[0])
    v4 = min(arg1[1], arg2[1])
    v5 = v4 - v3
    if v5 > 0 and v2(v5):
        return 'YES'
    return 'NO'
