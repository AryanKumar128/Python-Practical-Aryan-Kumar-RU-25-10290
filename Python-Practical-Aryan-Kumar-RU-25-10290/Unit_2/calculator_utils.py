# Name: Aryan Kumar
# Roll Number: RU-25-10290
# Unit: 2
# Question Number: 2.3 (Helper Module)
# Scientific calculator operations and custom exception.

import math

class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""

def calculate(operation, a, b=None):
    if operation == "add": return a + b
    if operation == "subtract": return a - b
    if operation == "multiply": return a * b
    if operation == "divide": return a / b
    if operation == "power": return a ** b
    if operation == "sqrt":
        if a < 0: raise NegativeSqrtError("Cannot calculate real square root of a negative number.")
        return math.sqrt(a)
    if operation == "log":
        if a <= 0: raise ValueError("Logarithm input must be positive.")
        return math.log(a)
    if operation == "sin": return math.sin(math.radians(a))
    if operation == "cos": return math.cos(math.radians(a))
    if operation == "tan": return math.tan(math.radians(a))
    raise ValueError("Unknown operation.")
