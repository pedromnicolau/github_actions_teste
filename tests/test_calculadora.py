# tests/test_calculadora.py
import pytest
from src.calculadora import somar, dividir, subtrair, multiplicar

def test_somar():
    assert somar(2, 3) == 5
    assert somar(-1, 1) == 0

def test_subtrair():
    assert subtrair(2, 3) == -1
    assert subtrair(200, 50) == 150

def test_multiplicar():
    assert multiplicar(10, 3) == 30
    assert multiplicar(2, 3) == 6

def test_dividir():
    assert dividir(10, 2) == 5
    with pytest.raises(ValueError):
        dividir(10, 0)
