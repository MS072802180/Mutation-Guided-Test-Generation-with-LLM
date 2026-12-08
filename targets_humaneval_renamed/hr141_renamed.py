"""HumanEval/141 (renamed variant of file_name_check)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """Create a function which takes a string representing a file's name, and returns
    'Yes' if the the file's name is valid, and returns 'No' otherwise.
    A file's name is considered to be valid if and only if all the following conditions 
    are met:
    - There should not be more than three digits ('0'-'9') in the file's name.
    - The file's name contains exactly one dot '.'
    - The substring before the dot should not be empty, and it starts with a letter from 
    the latin alphapet ('a'-'z' and 'A'-'Z').
    - The substring after the dot should be one of these: ['txt', 'exe', 'dll']
    Examples:
    solve("example.txt") # => 'Yes'
    solve("1example.dll") # => 'No' (the name should start with a latin alphapet letter)
    """
    v1 = ['txt', 'exe', 'dll']
    v2 = arg1.split(sep='.')
    if len(v2) != 2:
        return 'No'
    if not v2[1] in v1:
        return 'No'
    if len(v2[0]) == 0:
        return 'No'
    if not v2[0][0].isalpha():
        return 'No'
    v3 = len([v4 for v4 in v2[0] if v4.isdigit()])
    if v3 > 3:
        return 'No'
    return 'Yes'
