import sys
sys.path.insert(0, "src")

from app import add, subtract, multiply

def test_add():
    assert add(2, 3) == 5

def test_subtract():
    assert subtract(5, 2) == 3

if __name__ == "__main__":
    test_add()
    test_subtract()
    print("All tests passed!")

def test_multiply():
    assert multiply(3, 4) == 12
