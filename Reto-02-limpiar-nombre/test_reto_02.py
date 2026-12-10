import pytest
from reto_02 import limpiar_nombre

@pytest.mark.parametrize("nombre,esperado", [
    ("  ana  ", "ANA"), ("Juan Pérez", "JUAN PÉREZ"),
    ("  maría josé ", "MARÍA JOSÉ"), ("PYTHON", "PYTHON"), ("   ", ""),
])
def test_limpiar_nombre(nombre, esperado):
    assert limpiar_nombre(nombre) == esperado
