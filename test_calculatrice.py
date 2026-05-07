from calculatrice import additionner, soustraire, multiplier, diviser
import pytest

def test_additionner():
    assert additionner(2, 3) == 5
    assert additionner(-1, 1) == 0

def test_soustraire():
    assert soustraire(10, 4) == 6
    assert soustraire(0, 5) == -5

def test_multiplier():
    assert multiplier(3, 7) == 21
    assert multiplier(-2, 4) == -8
