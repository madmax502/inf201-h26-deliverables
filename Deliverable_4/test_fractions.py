"""pytest tests for the Fraction class in Deliverable_4.py (Task 2)."""

import pytest

from Deliverable_4 import Fraction


def test_fraction_initialization():
    frac = Fraction(1, 2)
    assert frac.numerator == 1
    assert frac.denominator == 2


def test_fraction_equality():
    frac1 = Fraction(1, 2)
    frac2 = Fraction(2, 4)
    assert frac1 == frac2


def test_fraction_inequality():
    frac1 = Fraction(1, 2)
    frac2 = Fraction(1, 3)
    assert frac1 != frac2


def test_fraction_less_than():
    frac1 = Fraction(1, 2)
    frac2 = Fraction(2, 3)
    assert frac1 < frac2


def test_fraction_less_than_or_equal():
    frac1 = Fraction(1, 2)
    frac2 = Fraction(2, 4)
    assert frac1 <= frac2


def test_fraction_greater_than():
    frac1 = Fraction(2, 3)
    frac2 = Fraction(1, 2)
    assert frac1 > frac2


def test_fraction_greater_than_or_equal():
    frac1 = Fraction(2, 4)
    frac2 = Fraction(1, 2)
    assert frac1 >= frac2


def test_fraction_addition():
    frac1 = Fraction(1, 2)
    frac2 = Fraction(1, 3)
    result = frac1 + frac2
    assert result == Fraction(5, 6)


def test_fraction_subtraction():
    frac1 = Fraction(1, 2)
    frac2 = Fraction(1, 3)
    result = frac1 - frac2
    assert result == Fraction(1, 6)


def test_fraction_multiplication():
    frac1 = Fraction(1, 2)
    frac2 = Fraction(2, 3)
    result = frac1 * frac2
    assert result == Fraction(1, 3)


def test_fraction_division():
    frac1 = Fraction(1, 2)
    frac2 = Fraction(2, 3)
    result = frac1 / frac2
    assert result == Fraction(3, 4)


def test_invalid_denominator():
    with pytest.raises(ValueError):
        Fraction(1, 0)

    with pytest.raises(ValueError):
        Fraction(1, -2)


def test_invalid_type():
    with pytest.raises(TypeError):
        Fraction(1.5, 2)

    with pytest.raises(TypeError):
        Fraction(1, 2.5)


def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        Fraction(1, 2) / Fraction(0, 1)


def test_fraction_str():
    frac = Fraction(1, 2)
    assert str(frac) == "1/2"


def test_fraction_repr():
    frac = Fraction(1, 2)
    assert repr(frac) == "Fraction(1, 2)"
