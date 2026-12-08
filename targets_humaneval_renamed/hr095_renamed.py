"""HumanEval/95 (renamed variant of check_dict_case)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """
    Given a dictionary, return True if all keys are strings in lower 
    case or all keys are strings in upper case, else return False.
    The function should return False is the given dictionary is empty.
    Examples:
    solve({"a":"apple", "b":"banana"}) should return True.
    solve({"a":"apple", "A":"banana", "B":"banana"}) should return False.
    solve({"a":"apple", 8:"banana", "a":"apple"}) should return False.
    solve({"Name":"John", "Age":"36", "City":"Houston"}) should return False.
    solve({"STATE":"NC", "ZIP":"12345" }) should return True.
    """
    if len(arg1.keys()) == 0:
        return False
    else:
        v1 = 'start'
        for v2 in arg1.keys():
            if isinstance(v2, str) == False:
                v1 = 'mixed'
                break
            if v1 == 'start':
                if v2.isupper():
                    v1 = 'upper'
                elif v2.islower():
                    v1 = 'lower'
                else:
                    break
            elif v1 == 'upper' and (not v2.isupper()) or (v1 == 'lower' and (not v2.islower())):
                v1 = 'mixed'
                break
            else:
                break
        return v1 == 'upper' or v1 == 'lower'
