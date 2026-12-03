"""Errores de RutiLang. Todos indican línea y columna donde ocurrió el problema."""


class RutiLangError(Exception):
    """Error base del lenguaje."""

    tipo = "Error"

    def __init__(self, mensaje, linea, columna):
        self.mensaje = mensaje
        self.linea = linea
        self.columna = columna
        super().__init__(f"{self.tipo} en línea {linea}, columna {columna}: {mensaje}")


class ErrorLexico(RutiLangError):
    tipo = "Error léxico"


class ErrorSintactico(RutiLangError):
    tipo = "Error sintáctico"


class ErrorSemantico(RutiLangError):
    tipo = "Error semántico"
