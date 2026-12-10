import pytest
from reto_06 import sumar_primeros_pares

@pytest.mark.parametrize("lista,n,esperado", [
    ([1, 2, 3, 4, 5, 6], 2, 6), ([2, 4, 6, 8], 3, 12),
    ([1, 3, 5, 7], 2, 0), ([2, 3, 4, 5, 6], 1, 2),
    ([2, 4, 6], 0, 0), ([1, 2, 3, 4], 5, 6),
])
def test_sumar_primeros_pares(lista, n, esperado):
    assert sumar_primeros_pares(lista, n) == esperado
