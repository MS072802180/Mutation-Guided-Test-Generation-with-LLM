"""HumanEval/102 (renamed variant of choose_num)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2):
    """This function takes two positive numbers arg1 and arg2 and returns the
    biggest even integer number that is in the range [arg1, arg2] inclusive. If 
    there's no such number, then the function should return -1.

    For example:
    solve(12, 15) = 14
    solve(13, 12) = -1
    """
    if arg1 > arg2:
        return -1
    if arg2 % 2 == 0:
        return arg2
    if arg1 == arg2:
        return -1
    return arg2 - 1
