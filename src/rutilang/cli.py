"""Línea de comandos de RutiLang.

Uso:
    rutilang archivo.rut                     Valida la rutina y muestra un resumen
    rutilang archivo.rut --validar           Solo valida (sin resumen)
    rutilang archivo.rut --tokens            Muestra también los tokens
    rutilang archivo.rut --exportar tabla    Exporta a tabla (disponible en el Sprint 3)
    rutilang archivo.rut --exportar json     Exporta a JSON (disponible en el Sprint 3)
"""
import argparse
import sys
from pathlib import Path

from .errores import RutiLangError
from .lexer import tokenizar
from .parser import analizar
from .validador import validar

FORMATOS = ("tabla", "json")


def resumen(rutina):
    lineas = [f'Rutina "{rutina.nombre}": {len(rutina.dias)} día(s)']
    for dia in rutina.dias:
        lineas.append(f"  {dia.nombre}:")
        for ej in dia.ejercicios:
            descanso = f", descanso {ej.descanso}s" if ej.descanso else ""
            lineas.append(f"    - {ej.nombre}: {ej.series} series x {ej.reps} reps{descanso}")
    return "\n".join(lineas)


def main(argv=None):
    p = argparse.ArgumentParser(prog="rutilang", description="Valida rutinas escritas en RutiLang.")
    p.add_argument("archivo", help="archivo .rut a validar")
    p.add_argument("--validar", action="store_true", help="solo validar, sin mostrar el resumen")
    p.add_argument("--tokens", action="store_true", help="mostrar los tokens del archivo")
    p.add_argument("--exportar", metavar="FORMATO", help="exportar a 'tabla' o 'json'")
    args = p.parse_args(argv)

    if args.exportar is not None and args.exportar not in FORMATOS:
        print(f"Formato de exportación no válido: '{args.exportar}'. "
              f"Opciones permitidas: {', '.join(FORMATOS)}", file=sys.stderr)
        return 1

    ruta = Path(args.archivo)
    if not ruta.exists():
        print(f"Archivo no encontrado: {ruta}", file=sys.stderr)
        return 1
    texto = ruta.read_text(encoding="utf-8")
    try:
        if args.tokens:
            for t in tokenizar(texto):
                print(f"{t.linea}:{t.columna}\t{t.tipo}\t{t.valor}")
        rutina = analizar(texto)
    except RutiLangError as e:
        print(e, file=sys.stderr)
        return 1
    errores = validar(rutina)
    if errores:
        for e in errores:
            print(e, file=sys.stderr)
        return 1
    print("Rutina válida")
    if args.exportar:
        print(f"La exportación a {args.exportar} se implementa en el Sprint 3 (TECH-06).")
    elif not args.validar:
        print(resumen(rutina))
    return 0


if __name__ == "__main__":
    sys.exit(main())
