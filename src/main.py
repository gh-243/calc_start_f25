from __future__ import annotations

from typing import Union

Number = Union[int, float]


def addition(a: Number, b: Number) -> Number:
    """Return the sum of a and b."""
    return a + b


def subtraction(a: Number, b: Number) -> Number:
    """Return the difference a - b."""
    return a - b


def multiplication(a: Number, b: Number) -> Number:
    """Return the product a * b."""
    return a * b


def division(a: Number, b: Number) -> Number:
    """Return the quotient a / b.

    Raises:
        ZeroDivisionError: if b == 0
    """
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b
