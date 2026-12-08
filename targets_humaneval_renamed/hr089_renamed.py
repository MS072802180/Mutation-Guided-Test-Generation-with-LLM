"""HumanEval/89 (renamed variant of encrypt)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """Create a function solve that takes a string as an argument and
    returns a string encrypted with the alphabet being rotated. 
    The alphabet should be rotated in a manner such that the letters 
    shift down by two multiplied to two places.
    For example:
    solve('hi') returns 'lm'
    solve('asdfghjkl') returns 'ewhjklnop'
    solve('gf') returns 'kj'
    solve('et') returns 'ix'
    """
    v1 = 'abcdefghijklmnopqrstuvwxyz'
    v2 = ''
    for v3 in arg1:
        if v3 in v1:
            v2 += v1[(v1.index(v3) + 2 * 2) % 26]
        else:
            v2 += v3
    return v2
