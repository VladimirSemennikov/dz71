import pytest

from main import is_even

def test_is_even():
    assert is_even(15) == False
    assert is_even(44) == True
    assert is_even(55) == False
