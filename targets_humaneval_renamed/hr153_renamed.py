"""HumanEval/153 (renamed variant of Strongest_Extension)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1, arg2):
    """You will be given the name of a class (a string) and a list of arg2.
    The arg2 are to be used to load additional classes to the class. The
    strength of the extension is as follows: Let CAP be the number of the uppercase
    letters in the extension's name, and let SM be the number of lowercase letters 
    in the extension's name, the strength is given by the fraction CAP - SM. 
    You should find the strongest extension and return a string in this 
    format: ClassName.StrongestExtensionName.
    If there are two or more arg2 with the same strength, you should
    choose the one that comes first in the list.
    For example, if you are given "Slices" as the class and a list of the
    arg2: ['SErviNGSliCes', 'Cheese', 'StuFfed'] then you should
    return 'Slices.SErviNGSliCes' since 'SErviNGSliCes' is the strongest extension 
    (its strength is -1).
    Example:
    for solve('my_class', ['AA', 'Be', 'CC']) == 'my_class.AA'
    """
    v1 = arg2[0]
    v2 = len([v6 for v6 in arg2[0] if v6.isalpha() and v6.isupper()]) - len([v6 for v6 in arg2[0] if v6.isalpha() and v6.islower()])
    for v3 in arg2:
        v5 = len([v6 for v6 in v3 if v6.isalpha() and v6.isupper()]) - len([v6 for v6 in v3 if v6.isalpha() and v6.islower()])
        if v5 > v2:
            v1 = v3
            v2 = v5
    v4 = arg1 + '.' + v1
    return v4
