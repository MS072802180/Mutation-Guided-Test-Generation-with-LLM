"""HumanEval/125 (renamed variant of split_words)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Given a string of words, return a list of words split on whitespace, if no whitespaces exists in the text you
    should split on commas ',' if no commas exists you should return the number of lower-case letters with odd order in the
    alphabet, ord('a') = 0, ord('b') = 1, ... ord('z') = 25
    Examples
    solve("Hello world!") ➞ ["Hello", "world!"]
    solve("Hello,world!") ➞ ["Hello", "world!"]
    solve("abcdef") == 3 
    """
    if ' ' in arg1:
        return arg1.split()
    elif ',' in arg1:
        return arg1.replace(',', ' ').split()
    else:
        return len([v1 for v1 in arg1 if v1.islower() and ord(v1) % 2 == 0])
