"""HumanEval/161 (renamed variant of solve)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """You are given a string arg1.
    if arg1[i] is a letter, reverse its case from lower to upper or vise versa, 
    otherwise keep it as it is.
    If the string contains no letters, reverse the string.
    The function should return the resulted string.
    Examples
    solve("1234") = "4321"
    solve("ab") = "AB"
    solve("#a@C") = "#A@c"
    """
    v1 = 0
    v2 = 0
    v3 = list(arg1)
    for v4 in arg1:
        if v4.isalpha():
            v3[v2] = v4.swapcase()
            v1 = 1
        v2 += 1
    arg1 = ''
    for v4 in v3:
        arg1 += v4
    if v1 == 0:
        return arg1[len(arg1)::-1]
    return arg1
