"""A deliberately weak hand-written suite for triangle, used by --selftest."""
from triangle import classify_triangle


def test_equilateral():
    assert classify_triangle(3, 3, 3) == "equilateral"


def test_isosceles():
    assert classify_triangle(3, 3, 4) == "isosceles"


def test_scalene():
    assert classify_triangle(3, 4, 5) == "scalene"


def test_negative_side():
    assert classify_triangle(-1, 2, 2) == "not a triangle"
