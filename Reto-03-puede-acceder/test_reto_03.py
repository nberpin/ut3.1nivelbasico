import pytest
from reto_03 import puede_acceder

@pytest.mark.parametrize("edad,entrada,dentro,aforo,esperado", [
    (20, True, 50, 100, True), (18, True, 99, 100, True),
    (17, True, 50, 100, False), (20, False, 50, 100, False),
    (20, True, 100, 100, False), (30, True, 101, 100, False),
])
def test_puede_acceder(edad, entrada, dentro, aforo, esperado):
    assert puede_acceder(edad, entrada, dentro, aforo) is esperado
