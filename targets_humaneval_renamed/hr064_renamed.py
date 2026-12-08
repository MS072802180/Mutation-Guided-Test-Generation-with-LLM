"""HumanEval/64 (renamed variant of vowels_count)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""
FIX = '\nAdd more test cases.\n'

def solve(arg1):
    """Write a function solve which takes a string representing
    a word as input and returns the number of v1 in the string.
    Vowels in this case are 'a', 'e', 'i', 'o', 'u'. Here, 'y' is also a
    vowel, but only when it is at the end of the given word.

    Example:
    >>> solve("abcde")
    2
    >>> solve("ACEDY")
    3
    """
    v1 = 'aeiouAEIOU'
    v2 = sum((v3 in v1 for v3 in arg1))
    if arg1[-1] == 'y' or arg1[-1] == 'Y':
        v2 += 1
    return v2
