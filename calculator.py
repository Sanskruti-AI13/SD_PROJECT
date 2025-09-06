# calculator.py
# All calculator functions including advanced and trigonometric

import math

# Basic operations
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

# Advanced operations
def percentage(x):
    return x / 100

def square(x):
    return x * x

def square_root(x):
    if x < 0:
        raise ValueError("Cannot take square root of negative number")
    return x ** 0.5

def power(x, y):
    return x ** y

def negate(x):
    return -x

# Trigonometric operations (input in degrees)
def sin(x):
    return math.sin(math.radians(x))

def cos(x):
    return math.cos(math.radians(x))

def tan(x):
    if (x % 180) == 90:  # handle undefined tan
        raise ValueError("Tangent undefined at 90 + 180n degrees")
    return math.tan(math.radians(x))
