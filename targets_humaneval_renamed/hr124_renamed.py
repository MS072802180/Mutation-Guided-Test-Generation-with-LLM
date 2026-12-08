"""HumanEval/124 (renamed variant of valid_date)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """You have to write a function which validates a given arg1 string and
    returns True if the arg1 is valid otherwise False.
    The arg1 is valid if all of the following rules are satisfied:
    1. The arg1 string is not empty.
    2. The number of days is not less than 1 or higher than 31 days for months 1,3,5,7,8,10,12. And the number of days is not less than 1 or higher than 30 days for months 4,6,9,11. And, the number of days is not less than 1 or higher than 29 for the v1 2.
    3. The months should not be less than 1 or higher than 12.
    4. The arg1 should be in the format: mm-dd-yyyy

    for example: 
    solve('03-11-2000') => True

    solve('15-01-2012') => False

    solve('04-0-2040') => False

    solve('06-04-2020') => True

    solve('06/04/2020') => False
    """
    try:
        arg1 = arg1.strip()
        v1, v2, v3 = arg1.split('-')
        v1, v2, v3 = (int(v1), int(v2), int(v3))
        if v1 < 1 or v1 > 12:
            return False
        if v1 in [1, 3, 5, 7, 8, 10, 12] and v2 < 1 or v2 > 31:
            return False
        if v1 in [4, 6, 9, 11] and v2 < 1 or v2 > 30:
            return False
        if v1 == 2 and v2 < 1 or v2 > 29:
            return False
    except:
        return False
    return True
