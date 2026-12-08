"""HumanEval/98 (renamed variant of count_upper)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Given a string arg1, v1 the number of uppercase vowels in even indices.
    
    For example:
    solve('aBCdEf') returns 1
    solve('abcdefg') returns 0
    solve('dBBE') returns 0
    """
    v1 = 0
    for v2 in range(0, len(arg1), 2):
        if arg1[v2] in 'AEIOU':
            v1 += 1
    return v1
