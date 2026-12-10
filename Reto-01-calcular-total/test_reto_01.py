import pytest
from reto_01 import calcular_total

@pytest.mark.parametrize("precio,cantidad,esperado", [
    (10, 3, 30), (2.5, 4, 10.0), (1.235, 2, 2.47),
    (19.99, 3, 59.97), (0.1, 0.2, 0.02),
])
def test_calcular_total(precio, cantidad, esperado):
    assert calcular_total(precio, cantidad) == esperado
