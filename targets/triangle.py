"""Triangle problem (Jorgensen & DeVries, Software Testing: A Craftsman's Approach)."""


def classify_triangle(a: int, b: int, c: int) -> str:
    """Classify a triangle by its side lengths.

    Returns 'equilateral', 'isosceles', 'scalene', or 'not a triangle'.
    Any side <= 0, or sides that violate the triangle inequality
    (one side >= the sum of the other two), give 'not a triangle'.
    """
    if a <= 0 or b <= 0 or c <= 0:
        return "not a triangle"
    if a + b <= c or a + c <= b or b + c <= a:
        return "not a triangle"
    if a == b == c:
        return "equilateral"
    if a == b or a == c or b == c:
        return "isosceles"
    return "scalene"
