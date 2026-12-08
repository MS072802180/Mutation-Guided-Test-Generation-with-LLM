"""HumanEval/50 (renamed variant of decode_shift)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def encode_shift(s: str):
    """
    returns encoded string by shifting every character by 5 in the alphabet.
    """
    return ''.join([chr((ord(ch) + 5 - ord('a')) % 26 + ord('a')) for ch in s])

def solve(arg1: str):
    """
    takes as input string encoded with encode_shift function. Returns decoded string.
    """
    return ''.join([chr((ord(v1) - 5 - ord('a')) % 26 + ord('a')) for v1 in arg1])
