"""HumanEval/101 (renamed variant of words_string)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    You will be given a string of words separated by commas or spaces. Your task is
    to split the string into words and return an array of the words.
    
    For example:
    solve("Hi, my name is John") == ["Hi", "my", "name", "is", "John"]
    solve("One, two, three, four, five, six") == ["One", "two", "three", "four", "five", "six"]
    """
    if not arg1:
        return []
    v1 = []
    for v2 in arg1:
        if v2 == ',':
            v1.append(' ')
        else:
            v1.append(v2)
    v1 = ''.join(v1)
    return v1.split()
