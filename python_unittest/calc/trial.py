
import math

def _validate_inputs(a, b):
    """Helper function to validate inputs."""
    if any(isinstance(x, str) for x in (a, b)):
        raise TypeError("Inputs must be numbers, not strings")
    if any(math.isnan(x) for x in (a, b)):
        raise ValueError("Inputs cannot be NaN")
        
def add(a, b):
    _validate_inputs(a, b)
    return a + b

def subtract(a, b):
    _validate_inputs(a, b)
    return a - b

def multiply(a, b):
    _validate_inputs(a, b)
    return a * b

def divide(a, b):
    _validate_inputs(a, b)
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a / b