"""HumanEval/51 (renamed variant of remove_vowels)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    solve is a function that takes string and returns string without vowels.
    >>> solve('')
    ''
    >>> solve("abcdef
ghijklm")
    'bcdf
ghjklm'
    >>> solve('abcdef')
    'bcdf'
    >>> solve('aaaaa')
    ''
    >>> solve('aaBAA')
    'B'
    >>> solve('zbcd')
    'zbcd'
    """
    return ''.join([v1 for v1 in arg1 if v1.lower() not in ['a', 'e', 'i', 'o', 'u']])
