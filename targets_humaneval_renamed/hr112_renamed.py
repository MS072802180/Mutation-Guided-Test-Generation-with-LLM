"""HumanEval/112 (renamed variant of reverse_delete)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2):
    """Task
    We are given two strings arg1 and arg2, you have to deleted all the characters in arg1 that are equal to any character in arg2
    then check if the result string is palindrome.
    A string is called palindrome if it reads the same backward as forward.
    You should return a tuple containing the result string and True/False for the check.
    Example
    For arg1 = "abcde", arg2 = "ae", the result should be ('bcd',False)
    For arg1 = "abcdef", arg2 = "b"  the result should be ('acdef',False)
    For arg1 = "abcdedcba", arg2 = "ab", the result should be ('cdedc',True)
    """
    arg1 = ''.join([v1 for v1 in arg1 if v1 not in arg2])
    return (arg1, arg1[::-1] == arg1)
