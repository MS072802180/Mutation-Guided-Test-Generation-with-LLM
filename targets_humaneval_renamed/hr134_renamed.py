"""HumanEval/134 (renamed variant of check_if_last_char_is_a_letter)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Create a function that returns True if the last character
    of a given string is an alphabetical character and is not
    a part of a word, and False otherwise.
    Note: "word" is a group of characters separated by space.

    Examples:
    solve("apple pie") ➞ False
    solve("apple pi e") ➞ True
    solve("apple pi e ") ➞ False
    solve("") ➞ False 
    """
    v1 = arg1.split(' ')[-1]
    return True if len(v1) == 1 and 97 <= ord(v1.lower()) <= 122 else False
