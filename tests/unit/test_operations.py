import pytest
from src.calculator.operations import add, subtract, multiply
from decimal import Decimal, ROUND_HALF_UP

def test_add_two_positive_integers():
    assert add(1, 2) == 3.0

def test_add_two_negative_integers():
    assert add(-1, -2) == -3.0

def test_add_positive_and_negative_integer():
    assert add(1, -2) == -1.0
    assert add(-1, 2) == 1.0

def test_add_two_floats_with_rounding():
    assert add(0.1, 0.2) == 0.30
    assert add(0.123, 0.456) == 0.58
    assert add(1.005, 2.005) == 3.01

def test_add_integer_and_float_with_rounding():
    assert add(1, 0.5) == 1.50
    assert add(0.5, 1) == 1.50
    assert add(1, 0.005) == 1.01

def test_add_with_zero():
    assert add(0, 5) == 5.0
    assert add(5, 0) == 5.0
    assert add(0, 0) == 0.0

def test_add_non_numeric_input():
    with pytest.raises(TypeError):
        add("1", 2)
    with pytest.raises(TypeError):
        add(1, "2")
    with pytest.raises(TypeError):
        add("1", "2")

# Tests for subtract function
def test_subtract_two_positive_integers():
    assert subtract(5, 2) == 3.0

def test_subtract_two_negative_integers():
    assert subtract(-5, -2) == -3.0

def test_subtract_positive_and_negative_integer():
    assert subtract(5, -2) == 7.0
    assert subtract(-5, 2) == -7.0

def test_subtract_two_floats_with_rounding():
    assert subtract(0.3, 0.1) == 0.20
    assert subtract(0.456, 0.123) == 0.33
    assert subtract(2.005, 1.005) == 1.00
    assert subtract(1.01, 0.005) == 1.01

def test_subtract_integer_and_float_with_rounding():
    assert subtract(1, 0.5) == 0.50
    assert subtract(0.5, 1) == -0.50
    assert subtract(1, 0.005) == 1.00

def test_subtract_with_zero():
    assert subtract(0, 5) == -5.0
    assert subtract(5, 0) == 5.0
    assert subtract(0, 0) == 0.0

def test_subtract_non_numeric_input():
    with pytest.raises(TypeError):
        subtract("1", 2)
    with pytest.raises(TypeError):
        subtract(1, "2")
    with pytest.raises(TypeError):
        subtract("1", "2")

# Tests for multiply function
def test_multiply_two_positive_integers():
    assert multiply(2, 3) == 6.0

def test_multiply_two_negative_integers():
    assert multiply(-2, -3) == 6.0

def test_multiply_positive_and_negative_integer():
    assert multiply(2, -3) == -6.0
    assert multiply(-2, 3) == -6.0

def test_multiply_two_floats_with_rounding():
    assert multiply(0.1, 0.2) == 0.02
    assert multiply(0.123, 0.456) == 0.06
    assert multiply(1.005, 2.005) == 2.02

def test_multiply_integer_and_float_with_rounding():
    assert multiply(2, 0.5) == 1.00
    assert multiply(0.5, 2) == 1.00
    assert multiply(1, 0.005) == 0.01

def test_multiply_with_zero():
    assert multiply(0, 5) == 0.0
    assert multiply(5, 0) == 0.0
    assert multiply(0, 0) == 0.0

def test_multiply_with_one():
    assert multiply(1, 5) == 5.0
    assert multiply(5, 1) == 5.0
    assert multiply(1, 1) == 1.0

def test_multiply_non_numeric_input():
    with pytest.raises(TypeError):
        multiply("1", 2)
    with pytest.raises(TypeError):
        multiply(1, "2")
    with pytest.raises(TypeError):
        multiply("1", "2")
