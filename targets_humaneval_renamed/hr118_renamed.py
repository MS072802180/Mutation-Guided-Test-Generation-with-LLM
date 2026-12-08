"""HumanEval/118 (renamed variant of get_closest_vowel)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """You are given a arg1. Your task is to find the closest vowel that stands between 
    two consonants from the right side of the arg1 (case sensitive).
    
    Vowels in the beginning and ending doesn't count. Return empty string if you didn't
    find any vowel met the above condition. 

    You may assume that the given string contains English letter only.

    Example:
    solve("yogurt") ==> "u"
    solve("FULL") ==> "U"
    solve("quick") ==> ""
    solve("ab") ==> ""
    """
    if len(arg1) < 3:
        return ''
    v1 = {'a', 'e', 'i', 'o', 'u', 'A', 'E', 'O', 'U', 'I'}
    for v2 in range(len(arg1) - 2, 0, -1):
        if arg1[v2] in v1:
            if arg1[v2 + 1] not in v1 and arg1[v2 - 1] not in v1:
                return arg1[v2]
    return ''
