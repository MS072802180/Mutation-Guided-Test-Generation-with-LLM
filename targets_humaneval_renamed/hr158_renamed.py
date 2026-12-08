"""HumanEval/158 (renamed variant of find_max)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """Write a function that accepts a list of strings.
    The list contains different arg1. Return the word with maximum number
    of unique characters. If multiple strings have maximum number of unique
    characters, return the one which comes first in lexicographical order.

    solve(["name", "of", "string"]) == "string"
    solve(["name", "enam", "game"]) == "enam"
    solve(["aaaaaaa", "bb" ,"cc"]) == ""aaaaaaa"
    """
    return sorted(arg1, key=lambda v1: (-len(set(v1)), v1))[0]
