"""HumanEval/113 (renamed variant of odd_count)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """Given a list of strings, where each string consists of only digits, return a list.
    Each element i of the output should be "the number of odd elements in the
    string i of the input." where all the i's should be replaced by the number
    of odd digits in the i'th string of the input.

    >>> solve(['1234567'])
    ["the number of odd elements 4n the str4ng 4 of the 4nput."]
    >>> solve(['3',"11111111"])
    ["the number of odd elements 1n the str1ng 1 of the 1nput.",
     "the number of odd elements 8n the str8ng 8 of the 8nput."]
    """
    v1 = []
    for v2 in arg1:
        v3 = sum((int(v4) % 2 == 1 for v4 in v2))
        v1.append('the number of odd elements ' + str(v3) + 'n the str' + str(v3) + 'ng ' + str(v3) + ' of the ' + str(v3) + 'nput.')
    return v1
