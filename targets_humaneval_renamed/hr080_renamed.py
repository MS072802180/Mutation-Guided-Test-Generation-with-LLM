"""HumanEval/80 (renamed variant of is_happy)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """You are given a string arg1.
    Your task is to check if the string is happy or not.
    A string is happy if its length is at least 3 and every 3 consecutive letters are distinct
    For example:
    solve(a) => False
    solve(aa) => False
    solve(abcd) => True
    solve(aabb) => False
    solve(adb) => True
    solve(xyy) => False
    """
    if len(arg1) < 3:
        return False
    for v1 in range(len(arg1) - 2):
        if arg1[v1] == arg1[v1 + 1] or arg1[v1 + 1] == arg1[v1 + 2] or arg1[v1] == arg1[v1 + 2]:
            return False
    return True
