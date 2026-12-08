"""HumanEval/77 (renamed variant of iscube)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Write arg1 function that takes an integer arg1 and returns True 
    if this ingeger is arg1 cube of some integer number.
    Note: you may assume the input is always valid.
    Examples:
    solve(1) ==> True
    solve(2) ==> False
    solve(-1) ==> True
    solve(64) ==> True
    solve(0) ==> True
    solve(180) ==> False
    """
    arg1 = abs(arg1)
    return int(round(arg1 ** (1.0 / 3))) ** 3 == arg1
