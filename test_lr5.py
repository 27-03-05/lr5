import pytest
from lr5 import *

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0

def test_is_even():
    assert is_even(2) == True
    assert is_even(3) == False

def test_reverse_string():
    assert reverse_string("hello") == "olleh"
    assert reverse_string("") == ""  

def test_find_max():
    assert find_max([1, 5, 3]) == 5
    with pytest.raises(ValueError):
        find_max([])  
def test_factorial():
    assert factorial(0) == 1
    assert factorial(5) == 120
    with pytest.raises(ValueError):
        factorial(-1)  

def test_count_vowels():
    assert count_vowels("hello") == 2
    assert count_vowels("xyz") == 0
 