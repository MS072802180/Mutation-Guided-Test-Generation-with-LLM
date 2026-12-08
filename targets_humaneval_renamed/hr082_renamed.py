"""HumanEval/82 (renamed variant of prime_length)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """Write a function that takes a arg1 and returns True if the arg1
    length is a prime number or False otherwise
    Examples
    solve('Hello') == True
    solve('abcdcba') == True
    solve('kittens') == True
    solve('orange') == False
    """
    v1 = len(arg1)
    if v1 == 0 or v1 == 1:
        return False
    for v2 in range(2, v1):
        if v1 % v2 == 0:
            return False
    return True
