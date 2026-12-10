# Retos de Python: funciones y listas

Repositorio de siete ejercicios para resolver en Visual Studio Code con `uv` y `pytest`.

## Preparación

1. Descarga el repositorio desde GitHub con **Code → Download ZIP** y descomprímelo.
2. Abre la carpeta principal en Visual Studio Code.
3. Abre una terminal en esa carpeta.

## Estructura

Cada carpeta contiene el enunciado y la función incompleta (`reto_XX.py`), además de sus pruebas (`test_reto_XX.py`).

```text
retos-python/
├── Reto-01-calcular-total/
├── Reto-02-limpiar-nombre/
├── Reto-03-puede-acceder/
├── Reto-04-resumen-lista/
├── Reto-05-sumar-pares/
├── Reto-06-sumar-primeros-pares/
└── Reto-07-imprimir-ranking/
```

## Instalación

```powershell
uv sync
```

Si Windows muestra un error de hardlinks, usa:

```powershell
uv sync --link-mode=copy
```

## Ejecutar todos los tests

```powershell
uv run pytest -v
```

Si el ejecutable `pytest` no se encuentra, prueba:

```powershell
uv run python -m pytest -v
```

Si el entorno virtual ya está activado:

```powershell
python -m pytest -v
```

## Ejecutar un reto concreto

Ejemplo para el reto 3:

```powershell
uv run pytest Reto-03-puede-acceder/test_reto_03.py -v
```

## Índice de retos

| Reto | Función | Contenido |
|---|---|---|
| 01 | `calcular_total(precio, cantidad)` | Multiplicación y redondeo |
| 02 | `limpiar_nombre(nombre)` | Cadenas: `strip()` y `upper()` |
| 03 | `puede_acceder(edad, tiene_entrada, personas_dentro, aforo)` | Condiciones y `and` |
| 04 | `resumen_lista(datos)` | Primer y último elemento |
| 05 | `sumar_pares(lista)` | Recorrido y suma de pares |
| 06 | `sumar_primeros_pares(lista, n)` | Contador y selección de pares |
| 07 | `imprimir_ranking(jugadores)` | Recorrido, numeración e impresión |

## Interpretación de resultados

- `PASSED`: prueba superada.
- `FAILED`: resultado distinto del esperado.
- `ERROR`: error durante la ejecución.

## Normas

- No modifiques los archivos de test.
- No cambies los nombres de las funciones ni sus parámetros.
- Completa las funciones en los archivos `reto_XX.py`.
- Ejecuta los tests antes de entregar.
