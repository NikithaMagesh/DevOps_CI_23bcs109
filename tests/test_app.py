import sys
sys.path.insert(0, "src")

from app import add, subtract, multiply, divide

def test_add():
    assert add(2, 3) == 5

def test_subtract():
    assert subtract(5, 2) == 3

def test_multiply():
    assert multiply(3, 4) == 12

def test_divide():
    assert divide(10, 2) == 5

if __name__ == "__main__":
    test_add()
    test_subtract()
    test_multiply()
    test_divide()
    print("All tests passed!")

def test_is_valid_divisor():
    assert is_valid_divisor(5) is True
    assert is_valid_divisor(0) is False
