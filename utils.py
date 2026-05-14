"""Functions used by other modules"""


def add(a: int, b: int) -> int:
    """This is adding two numbers"""
    return a + b


def subtract(a: int, b: int) -> int:
    """This is subtracting function"""
    return a - b


def multiply(a: int, b: int) -> int:
    """This is multiply function"""
    return a * b


def divide(a: int, b: int) -> float:
    """This is devide function"""
    return a / b


def natural_to_binary(num: int) -> str:
    """Convert a natural number to binary string"""
    if num < 0 or num > 100:
        raise ValueError("Number out of range")
    if not isinstance(num, int):
        raise TypeError("Number must be a string")
    return bin(num)[2:]
