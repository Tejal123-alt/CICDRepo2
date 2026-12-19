
from add import add

def test_addition():
    assert add(2, 3) == 5

def test_addition_with_zero():
    assert add(5, 0) == 5

def test_addition_negative():
    assert add(-2, -3) == -5
