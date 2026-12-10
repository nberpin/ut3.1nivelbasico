import pytest
from reto_05 import sumar_pares

@pytest.mark.parametrize("lista,esperado", [
    ([1, 2, 3, 4, 5, 6], 12), ([2, 4, 6, 8], 20),
    ([1, 3, 5, 7], 0), ([], 0), ([-2, -4, 3, 5], -6),
])
def test_sumar_pares(lista, esperado):
    assert sumar_pares(lista) == esperado
