"""HumanEval/66 (renamed variant of digitSum)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """Task
    Write a function that takes a string as input and returns the sum of the upper characters only'
    ASCII codes.

    Examples:
        solve("") => 0
        solve("abAB") => 131
        solve("abcCd") => 67
        solve("helloE") => 69
        solve("woArBld") => 131
        solve("aAaaaXa") => 153
    """
    if arg1 == '':
        return 0
    return sum((ord(v1) if v1.isupper() else 0 for v1 in arg1))
