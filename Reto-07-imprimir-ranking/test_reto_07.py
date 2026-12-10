import pytest
from reto_07 import imprimir_ranking

@pytest.mark.parametrize("jugadores,esperado", [
    (["Ana", "Luis", "Marta"], "===========\n1. Ana\n2. Luis\n3. Marta\n==========="),
    (["Jugador1"], "===========\n1. Jugador1\n==========="),
    ([], "===========\n==========="),
    (["Pepe", "Lucía"], "===========\n1. Pepe\n2. Lucía\n==========="),
])
def test_imprimir_ranking(jugadores, esperado, capsys):
    imprimir_ranking(jugadores)
    salida = capsys.readouterr().out.rstrip("\n")
    assert salida == esperado
