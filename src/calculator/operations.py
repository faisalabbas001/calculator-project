"""
Calculator operations module.
"""
from decimal import Decimal, ROUND_HALF_UP

def add(a: float | int, b: float | int) -> float:
    """
    Adds two numbers and returns the sum, rounded to 2 decimal places.

    Args:
        a (float | int): The first number.
        b (float | int): The second number.

    Returns:
        float: The sum of the two numbers, rounded to 2 decimal places.

    Raises:
        TypeError: If either a or b is not a numeric type (int or float).
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Inputs must be numeric (int or float).")
    a_dec = Decimal(str(a))
    b_dec = Decimal(str(b))
    result_dec = a_dec + b_dec
    return float(result_dec.quantize(Decimal('0.00'), rounding=ROUND_HALF_UP))

def subtract(a: float | int, b: float | int) -> float:
    """
    Subtracts the second number from the first and returns the difference,
    rounded to 2 decimal places.

    Args:
        a (float | int): The first number.
        b (float | int): The second number (subtrahend).

    Returns:
        float: The difference of the two numbers, rounded to 2 decimal places.

    Raises:
        TypeError: If either a or b is not a numeric type (int or float).
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Inputs must be numeric (int or float).")
    a_dec = Decimal(str(a))
    b_dec = Decimal(str(b))
    result_dec = a_dec - b_dec
    return float(result_dec.quantize(Decimal('0.00'), rounding=ROUND_HALF_UP))

def multiply(a: float | int, b: float | int) -> float:
    """
    Multiplies two numbers and returns the product, rounded to 2 decimal places.

    Args:
        a (float | int): The first number.
        b (float | int): The second number.

    Returns:
        float: The product of the two numbers, rounded to 2 decimal places.

    Raises:
        TypeError: If either a or b is not a numeric type (int or float).
    """
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Inputs must be numeric (int or float).")
    a_dec = Decimal(str(a))
    b_dec = Decimal(str(b))
    result_dec = a_dec * b_dec
    return float(result_dec.quantize(Decimal('0.00'), rounding=ROUND_HALF_UP))

