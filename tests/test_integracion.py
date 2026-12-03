"""Pruebas de integración: recorren el flujo completo con los ejemplos de examples/."""
from pathlib import Path

import pytest

from rutilang import ErrorSintactico, analizar, validar
from rutilang.cli import main

RAIZ = Path(__file__).resolve().parent.parent / "examples"
VALIDOS = sorted((RAIZ / "validos").glob("*.rut"))


@pytest.mark.parametrize("archivo", VALIDOS, ids=lambda p: p.name)
def test_ejemplos_validos_pasan_todo_el_flujo(archivo):
    assert validar(analizar(archivo.read_text(encoding="utf-8"))) == []


def test_ejemplo4_llave_sin_cerrar():
    with pytest.raises(ErrorSintactico):
        analizar((RAIZ / "invalidos/ejemplo4_llave_sin_cerrar.rut").read_text(encoding="utf-8"))


def test_ejemplo5_dia_inexistente():
    with pytest.raises(ErrorSintactico) as e:
        analizar((RAIZ / "invalidos/ejemplo5_dia_inexistente.rut").read_text(encoding="utf-8"))
    assert e.value.linea == 2


def test_ejemplo6_series_cero():
    errs = validar(analizar((RAIZ / "invalidos/ejemplo6_series_cero.rut").read_text(encoding="utf-8")))
    assert len(errs) == 1 and errs[0].linea == 3


def test_cli_valido(capsys):
    assert main([str(VALIDOS[1])]) == 0
    assert "Rutina válida" in capsys.readouterr().out


def test_cli_invalido(capsys):
    assert main([str(RAIZ / "invalidos/ejemplo6_series_cero.rut")]) == 1
    assert "línea 3" in capsys.readouterr().err


def test_cli_archivo_inexistente(capsys):
    assert main(["no_existe.rut"]) == 1
    assert "no encontrado" in capsys.readouterr().err


def test_cli_validar_devuelve_0(capsys):
    assert main([str(VALIDOS[0]), "--validar"]) == 0
    assert capsys.readouterr().out.strip() == "Rutina válida"


def test_cli_exportar_formato_invalido(capsys):
    assert main([str(VALIDOS[0]), "--exportar", "xml"]) == 1
    assert "tabla, json" in capsys.readouterr().err
