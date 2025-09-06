# test_calculator.py
# Unit tests for all functions including trigonometry
import pytest
from calculator import add, subtract, multiply, divide, percentage, square, square_root, power, negate, sin, cos, tan

# Basic functions
def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0

def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(3, 5) == -2

def test_multiply():
    assert multiply(4, 5) == 20
    assert multiply(0, 5) == 0

def test_divide():
    assert divide(10, 2) == 5
    with pytest.raises(ValueError):
        divide(10, 0)

# Advanced functions
def test_percentage():
    assert percentage(50) == 0.5
    assert percentage(200) == 2

def test_square():
    assert square(5) == 25
    assert square(-3) == 9

def test_square_root():
    assert square_root(16) == 4
    with pytest.raises(ValueError):
        square_root(-4)

def test_power():
    assert power(2, 3) == 8
    assert power(5, 0) == 1

def test_negate():
    assert negate(5) == -5
    assert negate(-10) == 10

# Trigonometric functions
def test_sin():
    assert round(sin(0), 6) == 0
    assert round(sin(30), 6) == 0.5

def test_cos():
    assert round(cos(0), 6) == 1
    assert round(cos(60), 6) == 0.5

def test_tan():
    assert round(tan(0), 6) == 0
    assert round(tan(45), 6) == 1
    with pytest.raises(ValueError):
        tan(90)  # undefined
