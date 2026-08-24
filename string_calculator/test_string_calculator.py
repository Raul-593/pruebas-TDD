# Proyecto de QA aplicando metodología TDD
# Creación de una calculadora
import pytest
from string_calculator import add

def test_string_empty_zero():
    result = add("")
    assert result == 0

def test_single_number_return():
    result = add("1")
    assert result == 1

def test_add_two_number():
    result = add("1,2")
    assert result == 3

def test_add_number_undefine():
    result = add("1,2,3,4,5")
    assert result == 15

def test_new_delimiter():
    result = add("1\n2,3")
    assert result == 6

def test_custom_delimiter():
    result = add("//;\n1;2")
    assert result == 3

def test_negative_number():
    with pytest.raises(ValueError) as exc_info:
        add("1,-2,3,-4")
    assert "-2" in str(exc_info.value)
    assert  "-4" in str(exc_info.value)