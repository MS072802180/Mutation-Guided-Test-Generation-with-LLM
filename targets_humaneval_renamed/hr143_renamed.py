"""HumanEval/143 (renamed variant of words_in_sentence)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    You are given a string representing a arg1,
    the arg1 contains some words separated by a space,
    and you have to return a string that contains the words from the original arg1,
    whose lengths are prime numbers,
    the order of the words in the new string should be the same as the original one.

    Example 1:
        Input: arg1 = "This is a test"
        Output: "is"

    Example 2:
        Input: arg1 = "lets go for swimming"
        Output: "go for"

    Constraints:
        * 1 <= len(arg1) <= 100
        * arg1 contains only letters
    """
    v1 = []
    for v2 in arg1.split():
        v3 = 0
        if len(v2) == 1:
            v3 = 1
        for v4 in range(2, len(v2)):
            if len(v2) % v4 == 0:
                v3 = 1
        if v3 == 0 or len(v2) == 2:
            v1.append(v2)
    return ' '.join(v1)
