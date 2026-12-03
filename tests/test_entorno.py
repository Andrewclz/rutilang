"""Pruebas de arranque del Sprint 1: comprueban que el entorno y los ejemplos están listos."""
from pathlib import Path

import rutilang

RAIZ = Path(__file__).resolve().parent.parent
VALIDOS = sorted((RAIZ / "examples" / "validos").glob("*.rut"))
INVALIDOS = sorted((RAIZ / "examples" / "invalidos").glob("*.rut"))


def test_paquete_importa_y_tiene_version():
    assert rutilang.__version__ == "0.2.0"


def test_hay_tres_ejemplos_validos():
    assert len(VALIDOS) == 3


def test_hay_tres_ejemplos_invalidos():
    assert len(INVALIDOS) == 3


def test_los_ejemplos_validos_empiezan_con_rutina():
    for archivo in VALIDOS:
        lineas = [
            linea.strip()
            for linea in archivo.read_text(encoding="utf-8").splitlines()
            if linea.strip() and not linea.strip().startswith("#")
        ]
        assert lineas[0].startswith("rutina "), archivo.name


def test_la_gramatica_esta_en_docs():
    assert (RAIZ / "docs" / "gramatica.ebnf").exists()
