"""HumanEval/91 (renamed variant of is_bored)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    You'll be given a string of words, and your task is to count the number
    of boredoms. A boredom is a v2 that starts with the word "I".
    Sentences are delimited by '.', '?' or '!'.
   
    For example:
    >>> solve("Hello world")
    0
    >>> solve("The sky is blue. The sun is shining. I love this weather")
    1
    """
    import re
    v1 = re.split('[.?!]\\s*', arg1)
    return sum((v2[0:2] == 'I ' for v2 in v1))
