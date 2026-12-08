"""HumanEval/81 (renamed variant of numerical_letter_grade)

From OpenAI HumanEval (MIT License), https://github.com/openai/human-eval
Identifiers renamed (function -> solve, parameters -> argN, locals -> vN)
as a surface-level contamination check; behaviour is identical to the original."""

def solve(arg1):
    """It is the last week of the semester and the teacher has to give the arg1
    to students. The teacher has been making her own algorithm for grading.
    The only problem is, she has lost the code she used for grading.
    She has given you a list of GPAs for some students and you have to write 
    a function that can output a list of letter arg1 using the following table:
             GPA       |    Letter grade
              4.0                A+
            > 3.7                A 
            > 3.3                A- 
            > 3.0                B+
            > 2.7                B 
            > 2.3                B-
            > 2.0                C+
            > 1.7                C
            > 1.3                C-
            > 1.0                D+ 
            > 0.7                D 
            > 0.0                D-
              0.0                E
    

    Example:
    grade_equation([4.0, 3, 1.7, 2, 3.5]) ==> ['A+', 'B', 'C-', 'C', 'A-']
    """
    v1 = []
    for v2 in arg1:
        if v2 == 4.0:
            v1.append('A+')
        elif v2 > 3.7:
            v1.append('A')
        elif v2 > 3.3:
            v1.append('A-')
        elif v2 > 3.0:
            v1.append('B+')
        elif v2 > 2.7:
            v1.append('B')
        elif v2 > 2.3:
            v1.append('B-')
        elif v2 > 2.0:
            v1.append('C+')
        elif v2 > 1.7:
            v1.append('C')
        elif v2 > 1.3:
            v1.append('C-')
        elif v2 > 1.0:
            v1.append('D+')
        elif v2 > 0.7:
            v1.append('D')
        elif v2 > 0.0:
            v1.append('D-')
        else:
            v1.append('E')
    return v1
