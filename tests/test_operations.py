import math

import pytest

from src import main as calc


@pytest.mark.parametrize(
    "a,b,expected",
    [(0, 0, 0), (1, 2, 3), (-1, 2, 1), (2.5, 2.5, 5.0), (1e9, 1e9, 2e9)],
)
def test_addition(a, b, expected):
    assert calc.addition(a, b) == expected


@pytest.mark.parametrize(
    "a,b,expected",
    [(0, 0, 0), (5, 2, 3), (-1, -1, 0), (2.5, 0.5, 2.0)],
)
def test_subtraction(a, b, expected):
    assert calc.subtraction(a, b) == expected


@pytest.mark.parametrize(
    "a,b,expected",
    [(0, 0, 0), (3, 0, 0), (3, 4, 12), (-2, 4, -8), (2.5, 2.0, 5.0)],
)
def test_multiplication(a, b, expected):
    assert calc.multiplication(a, b) == expected


@pytest.mark.parametrize(
    "a,b,expected",
    [(4, 2, 2.0), (-9, 3, -3.0), (2.5, 0.5, 5.0), (1e6, 1e3, 1e3)],
)
def test_division(a, b, expected):
    assert math.isclose(calc.division(a, b), expected, rel_tol=1e-12, abs_tol=0.0)


def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        calc.division(1, 0)
