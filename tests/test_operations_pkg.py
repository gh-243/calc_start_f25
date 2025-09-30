# pylint: disable=no-name-in-module

"""Smoke tests for the operations package exports."""

# pylint: disable=missing-function-docstring

from src.operations import addition, division, multiplication, subtraction


def test_operations_pkg_exports_work():
    assert addition(1, 2) == 3
    assert subtraction(5, 2) == 3
    assert division(6, 2) == 3
    assert multiplication(3, 1) == 3
