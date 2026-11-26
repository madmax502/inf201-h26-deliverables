"""The Temperature class (Task 1) and the Fraction class (Task 2)."""


class Temperature:
    """A temperature in Celsius ('C'), Fahrenheit ('F') or Kelvin ('K')."""

    tolerance = 1e-9  # Used when comparing floating-point values

    def __init__(self, value: float, unit: str = 'C'):
        # The unit is case-insensitive, and Celsius is the default
        if not self.is_valid_unit(unit):
            raise ValueError(
                f"Invalid unit: {unit}. Must be 'C', 'F', or 'K'.")
        unit = unit.upper()

        # The temperature cannot be below absolute zero (0 K)
        if value < 0 and unit == 'K':
            raise ValueError("Temperature in Kelvin cannot be negative.")

        if value < -273.15 and unit == 'C':
            raise ValueError(
                "Temperature in Celsius cannot be below -273.15°C.")

        if value < -459.67 and unit == 'F':
            raise ValueError(
                "Temperature in Fahrenheit cannot be below -459.67°F.")

        self._value = float(value)
        self._unit = unit

    @staticmethod
    def is_valid_unit(unit: str) -> bool:
        """Return True if the unit is 'C', 'F' or 'K' (case-insensitive)."""
        return isinstance(unit, str) and unit.upper() in ('C', 'F', 'K')

    # value and unit are properties without a setter, so they are read-only
    @property
    def value(self) -> float:
        return self._value

    @property
    def unit(self) -> str:
        return self._unit

    # Conversion methods, using the formulas from the task
    def to_celsius(self) -> float:
        if self.unit == 'K':
            return self.value - 273.15
        if self.unit == 'F':
            return (self.value - 32) * 5 / 9
        return self.value

    def to_fahrenheit(self) -> float:
        if self.unit == 'C':
            return self.value * 9 / 5 + 32
        if self.unit == 'K':
            return (self.value - 273.15) * 9 / 5 + 32
        return self.value

    def to_kelvin(self) -> float:
        if self.unit == 'C':
            return self.value + 273.15
        if self.unit == 'F':
            return (self.value - 32) * 5 / 9 + 273.15
        return self.value

    def convert_to(self, target_unit: str) -> "Temperature":
        """Return a new Temperature converted to target_unit."""
        if not self.is_valid_unit(target_unit):
            raise ValueError(f"Invalid target unit: {target_unit}.")
        target_unit = target_unit.upper()

        if target_unit == 'C':
            return Temperature(self.to_celsius(), 'C')
        if target_unit == 'F':
            return Temperature(self.to_fahrenheit(), 'F')
        return Temperature(self.to_kelvin(), 'K')

    def __repr__(self) -> str:
        return f"Temperature({self.value}, '{self.unit}')"

    def __str__(self) -> str:
        # Kelvin is written without the degree sign
        if self.unit == 'K':
            return f"{self.value:.2f} K"
        return f"{self.value:.2f} °{self.unit}"

    # The comparisons convert both temperatures to Celsius, so different
    # units can be compared. NotImplemented is returned for other types.
    def __eq__(self, other):
        if not isinstance(other, Temperature):
            return NotImplemented
        return abs(self.to_celsius() - other.to_celsius()) <= self.tolerance

    def __ne__(self, other):
        if not isinstance(other, Temperature):
            return NotImplemented
        return not self == other

    def __lt__(self, other):
        if not isinstance(other, Temperature):
            return NotImplemented
        return self.to_celsius() < other.to_celsius() and self != other

    def __le__(self, other):
        if not isinstance(other, Temperature):
            return NotImplemented
        return self < other or self == other

    def __gt__(self, other):
        if not isinstance(other, Temperature):
            return NotImplemented
        return other < self

    def __ge__(self, other):
        if not isinstance(other, Temperature):
            return NotImplemented
        return self > other or self == other


class Fraction:
    """A fraction with an integer numerator and a positive denominator."""

    def __init__(self, numerator: int, denominator: int):
        # Both must be integers, and the denominator must be positive
        if not isinstance(numerator, int):
            raise TypeError("Numerator must be an integer.")

        if not isinstance(denominator, int):
            raise TypeError("Denominator must be an integer.")

        if denominator <= 0:
            raise ValueError("Denominator must be positive.")

        self.numerator = numerator
        self.denominator = denominator

    # The comparisons use cross-multiplication, so 1/2 == 2/4. This works
    # because the denominators are always positive.
    def __eq__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        return (self.numerator * other.denominator
                == other.numerator * self.denominator)

    def __ne__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        return not self == other

    def __lt__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        return (self.numerator * other.denominator
                < other.numerator * self.denominator)

    def __le__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        return self < other or self == other

    def __gt__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        return other < self

    def __ge__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        return self > other or self == other

    # Arithmetic: each operation returns a new Fraction
    def __add__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        numerator = (self.numerator * other.denominator
                     + other.numerator * self.denominator)
        denominator = self.denominator * other.denominator

        return Fraction(numerator, denominator)

    def __sub__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        numerator = (self.numerator * other.denominator
                     - other.numerator * self.denominator)
        denominator = self.denominator * other.denominator

        return Fraction(numerator, denominator)

    def __mul__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        numerator = self.numerator * other.numerator
        denominator = self.denominator * other.denominator

        return Fraction(numerator, denominator)

    def __truediv__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        if other.numerator == 0:
            raise ZeroDivisionError("Cannot divide by zero.")

        numerator = self.numerator * other.denominator
        denominator = self.denominator * other.numerator

        # Move a minus sign to the numerator, so the denominator stays > 0
        if denominator < 0:
            numerator = -numerator
            denominator = -denominator

        return Fraction(numerator, denominator)

    def __str__(self):
        return f"{self.numerator}/{self.denominator}"

    def __repr__(self):
        return f"Fraction({self.numerator}, {self.denominator})"
