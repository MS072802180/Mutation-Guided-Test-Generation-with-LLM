"""HumanEval/162 (renamed variant of string_to_md5)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Given a string 'arg1', return its md5 hash equivalent string.
    If 'arg1' is an empty string, return None.

    >>> solve('Hello world') == '3e25960a79dbc69b674cd4ec67a72c62'
    """
    import hashlib
    return hashlib.md5(arg1.encode('ascii')).hexdigest() if arg1 else None
