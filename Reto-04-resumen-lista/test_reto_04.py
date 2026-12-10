import pytest
from reto_04 import resumen_lista

@pytest.mark.parametrize("datos,esperado", [
    (["rojo", "verde", "azul"], "rojo-azul"), ([10, 20], "10-20"),
    (["Python", "Java", "C++", "Ruby"], "Python-Ruby"),
    ([1.5, 2.5, 3.5], "1.5-3.5"),
])
def test_resumen_lista(datos, esperado):
    assert resumen_lista(datos) == esperado
