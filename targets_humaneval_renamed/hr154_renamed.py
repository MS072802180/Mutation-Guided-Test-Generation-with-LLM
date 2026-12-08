"""HumanEval/154 (renamed variant of cycpattern_check)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2):
    """You are given 2 words. You need to return True if the second word or any of its rotations is arg1 substring in the first word
    solve("abcd","abd") => False
    solve("hello","ell") => True
    solve("whassup","psus") => False
    solve("abab","baa") => True
    solve("efef","eeff") => False
    solve("himenss","simen") => True

    """
    v1 = len(arg2)
    v2 = arg2 + arg2
    for v3 in range(len(arg1) - v1 + 1):
        for v4 in range(v1 + 1):
            if arg1[v3:v3 + v1] == v2[v4:v4 + v1]:
                return True
    return False
