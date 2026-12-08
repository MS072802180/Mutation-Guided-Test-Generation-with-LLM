"""HumanEval/79 (renamed variant of decimal_to_binary)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """You will be given a number in arg1 form and your task is to convert it to
    binary format. The function should return a string, with each character representing a binary
    number. Each character in the string will be '0' or '1'.

    There will be an extra couple of characters 'db' at the beginning and at the end of the string.
    The extra characters are there to help with the format.

    Examples:
    solve(15)   # returns "db1111db"
    solve(32)   # returns "db100000db"
    """
    return 'db' + bin(arg1)[2:] + 'db'
