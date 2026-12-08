"""HumanEval/111 (renamed variant of histogram)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """Given a string representing a space separated lowercase letters, return a dictionary
    of the letter with the most repetition and containing the corresponding count.
    If several letters have the same occurrence, return all of them.
    
    Example:
    solve('a b c') == {'a': 1, 'b': 1, 'c': 1}
    solve('a b b a') == {'a': 2, 'b': 2}
    solve('a b c a b') == {'a': 2, 'b': 2}
    solve('b b b b a') == {'b': 4}
    solve('') == {}

    """
    v1 = {}
    v2 = arg1.split(' ')
    v3 = 0
    for v4 in v2:
        if v2.count(v4) > v3 and v4 != '':
            v3 = v2.count(v4)
    if v3 > 0:
        for v4 in v2:
            if v2.count(v4) == v3:
                v1[v4] = v3
    return v1
