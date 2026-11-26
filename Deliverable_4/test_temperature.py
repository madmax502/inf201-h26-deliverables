"""pytest tests for the Temperature class in Deliverable_4.py (Task 1)."""

import pytest

from Deliverable_4 import Temperature


# 1. Initialization

def test_initialization():
    temp = Temperature(25, 'C')
    assert temp.value == 25
    assert temp.unit == 'C'


def test_default_unit():
    temp = Temperature(25)
    assert temp.unit == 'C'


def test_case_insensitive():
    assert Temperature(25, 'c').unit == 'C'
    assert Temperature(77, 'f').unit == 'F'
    assert Temperature(298.15, 'k').unit == 'K'


def test_readonly():
    temp = Temperature(25, 'C')

    with pytest.raises(AttributeError):
        temp.value = 30

    with pytest.raises(AttributeError):
        temp.unit = 'F'


# 2. Validation

def test_invalid_unit():
    with pytest.raises(ValueError):
        Temperature(25, 'X')


def test_below_absolute_zero():
    with pytest.raises(ValueError):
        Temperature(-274, 'C')

    with pytest.raises(ValueError):
        Temperature(-460, 'F')

    with pytest.raises(ValueError):
        Temperature(-1, 'K')


# 3. Conversions

def test_absolute_zero():
    temp = Temperature(-273.15, 'C')
    assert temp.to_fahrenheit() == pytest.approx(-459.67)
    assert temp.to_kelvin() == pytest.approx(0)


def test_crossover():
    temp = Temperature(-40, 'F')
    assert temp.to_celsius() == pytest.approx(-40)
    assert temp.to_kelvin() == pytest.approx(233.15)


def test_freezing_point():
    temp = Temperature(273.15, 'K')
    assert temp.to_celsius() == pytest.approx(0)
    assert temp.to_fahrenheit() == pytest.approx(32)


def test_body_temperature():
    temp = Temperature(37, 'C')
    assert temp.to_fahrenheit() == pytest.approx(98.6)
    assert temp.to_kelvin() == pytest.approx(310.15)


def test_boiling_point():
    temp = Temperature(100, 'C')
    assert temp.to_fahrenheit() == pytest.approx(212)
    assert temp.to_kelvin() == pytest.approx(373.15)


# 4. Round-trip conversion

def test_round_trip():
    original = Temperature(25, 'C')

    fahrenheit = original.convert_to('F')
    kelvin = fahrenheit.convert_to('K')
    celsius = kelvin.convert_to('C')

    assert celsius == original
    assert celsius.unit == 'C'


# 5. Cross-unit comparisons

def test_comparisons():
    temp1 = Temperature(0, 'C')
    temp2 = Temperature(32, 'F')
    temp3 = Temperature(373.15, 'K')

    assert temp1 == temp2
    assert temp1 != temp3
    assert temp1 < temp3
    assert temp1 <= temp2
    assert temp3 > temp1
    assert temp3 >= temp1


# 6. Formatting

def test_formatting():
    temp = Temperature(25, 'C')

    assert str(temp) == "25.00 °C"
    assert repr(temp) == "Temperature(25.0, 'C')"
