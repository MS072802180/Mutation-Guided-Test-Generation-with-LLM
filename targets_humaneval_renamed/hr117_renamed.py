"""HumanEval/117 (renamed variant of select_words)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2):
    """Given a string arg1 and a natural number arg2, you have been tasked to implement 
    a function that returns a list of all words from string arg1 that contain exactly 
    arg2 consonants, in order these words appear in the string arg1.
    If the string arg1 is empty then the function should return an empty list.
    Note: you may assume the input string contains only letters and spaces.
    Examples:
    solve("Mary had a little lamb", 4) ==> ["little"]
    solve("Mary had a little lamb", 3) ==> ["Mary", "lamb"]
    solve("simple white space", 2) ==> []
    solve("Hello world", 4) ==> ["world"]
    solve("Uncle sam", 3) ==> ["Uncle"]
    """
    v1 = []
    for v2 in arg1.split():
        v3 = 0
        for v4 in range(0, len(v2)):
            if v2[v4].lower() not in ['a', 'e', 'i', 'o', 'u']:
                v3 += 1
        if v3 == arg2:
            v1.append(v2)
    return v1
