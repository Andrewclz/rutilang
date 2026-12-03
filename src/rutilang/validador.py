"""Validador semántico de RutiLang: revisa reglas de significado que la gramática no cubre."""
from .errores import ErrorSemantico


def validar(rutina):
    """Devuelve la lista de errores semánticos (vacía si la rutina es válida)."""
    errores = []
    if not rutina.nombre.strip():
        errores.append(ErrorSemantico("el nombre de la rutina no puede estar vacío",
                                      rutina.linea, rutina.columna))
    vistos = {}
    for dia in rutina.dias:
        if dia.nombre in vistos:
            errores.append(ErrorSemantico(
                f"el día '{dia.nombre}' está repetido (ya aparece en la línea {vistos[dia.nombre]})",
                dia.linea, dia.columna))
        else:
            vistos[dia.nombre] = dia.linea
        for ej in dia.ejercicios:
            if not ej.nombre.strip():
                errores.append(ErrorSemantico("el nombre del ejercicio no puede estar vacío",
                                              ej.linea, ej.columna))
            if ej.series <= 0:
                errores.append(ErrorSemantico(
                    f"las series de '{ej.nombre}' deben ser mayores que 0", ej.linea, ej.columna))
            if ej.reps <= 0:
                errores.append(ErrorSemantico(
                    f"las repeticiones de '{ej.nombre}' deben ser mayores que 0", ej.linea, ej.columna))
            if ej.descanso is not None and ej.descanso <= 0:
                errores.append(ErrorSemantico(
                    f"el descanso de '{ej.nombre}' debe ser mayor que 0", ej.linea, ej.columna))
    return errores
