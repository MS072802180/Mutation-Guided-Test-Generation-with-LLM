"""HumanEval/76 (renamed variant of is_simple_power)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2):
    """Your task is to write a function that returns true if a number arg1 is a simple
    v1 of arg2 and false in other cases.
    arg1 is a simple v1 of arg2 if arg2**int=arg1
    For example:
    solve(1, 4) => true
    solve(2, 2) => true
    solve(8, 2) => true
    solve(3, 2) => false
    solve(3, 1) => false
    solve(5, 3) => false
    """
    if arg2 == 1:
        return arg1 == 1
    v1 = 1
    while v1 < arg1:
        v1 = v1 * arg2
    return v1 == arg1
