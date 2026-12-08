"""HumanEval/10 (renamed variant of make_palindrome)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def is_palindrome(string: str) -> bool:
    """ Test if given string is a palindrome """
    return string == string[::-1]

def solve(arg1: str) -> str:
    """ Find the shortest palindrome that begins with a supplied arg1.
    Algorithm idea is simple:
    - Find the longest postfix of supplied arg1 that is a palindrome.
    - Append to the end of the arg1 reverse of a arg1 prefix that comes before the palindromic suffix.
    >>> solve('')
    ''
    >>> solve('cat')
    'catac'
    >>> solve('cata')
    'catac'
    """
    if not arg1:
        return ''
    v1 = 0
    while not is_palindrome(arg1[v1:]):
        v1 += 1
    return arg1 + arg1[:v1][::-1]
