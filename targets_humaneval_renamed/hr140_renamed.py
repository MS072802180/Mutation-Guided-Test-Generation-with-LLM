"""HumanEval/140 (renamed variant of fix_spaces)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Given a string arg1, replace all spaces in it with underscores, 
    and if a string has more than 2 consecutive spaces, 
    then replace all consecutive spaces with - 
    
    solve("Example") == "Example"
    solve("Example 1") == "Example_1"
    solve(" Example 2") == "_Example_2"
    solve(" Example   3") == "_Example-3"
    """
    v1 = ''
    v2 = 0
    v3, v4 = (0, 0)
    while v2 < len(arg1):
        if arg1[v2] == ' ':
            v4 += 1
        else:
            if v4 - v3 > 2:
                v1 += '-' + arg1[v2]
            elif v4 - v3 > 0:
                v1 += '_' * (v4 - v3) + arg1[v2]
            else:
                v1 += arg1[v2]
            v3, v4 = (v2 + 1, v2 + 1)
        v2 += 1
    if v4 - v3 > 2:
        v1 += '-'
    elif v4 - v3 > 0:
        v1 += '_'
    return v1
