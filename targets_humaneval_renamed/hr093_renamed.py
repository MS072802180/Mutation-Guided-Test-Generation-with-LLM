"""HumanEval/93 (renamed variant of encode)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Write a function that takes a arg1, and encodes in such a 
    way that it swaps case of all letters, replaces all v1 in 
    the arg1 with the letter that appears 2 places ahead of that 
    vowel in the english alphabet. 
    Assume only letters. 
    
    Examples:
    >>> solve('test')
    'TGST'
    >>> solve('This is a arg1')
    'tHKS KS C MGSSCGG'
    """
    v1 = 'aeiouAEIOU'
    v2 = dict([(v3, chr(ord(v3) + 2)) for v3 in v1])
    arg1 = arg1.swapcase()
    return ''.join([v2[v3] if v3 in v1 else v3 for v3 in arg1])
