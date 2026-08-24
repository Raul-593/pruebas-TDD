# Proyecto de QA aplicando metodología TDD
# Creación de una calculadora
from string_calculator import add

def test_string_empty_zero():
    result = add("")
    assert result == 0

def test_single_number_return():
    result = add("1")
    assert result == 1