"""Analizador léxico de RutiLang: convierte el texto de un archivo .rut en una lista de tokens."""
import re
from dataclasses import dataclass

from .errores import ErrorLexico

PALABRAS_CLAVE = {"rutina", "dia", "ejercicio", "series", "reps", "descanso"}
DIAS = {"lunes", "martes", "miercoles", "jueves", "viernes", "sabado", "domingo"}

# Orden importante: DURACION antes que ENTERO para que "90s" no se lea como 90 y luego "s".
PATRONES = [
    ("ESPACIO", r"[ \t\r]+"),
    ("SALTO", r"\n"),
    ("COMENTARIO", r"#[^\n]*"),
    ("TEXTO", r'"[^"\n]*"'),
    ("DURACION", r"-?\d+s\b"),
    ("ENTERO", r"-?\d+"),
    ("PALABRA", r"[a-zA-Z_][a-zA-Z_0-9]*"),
    ("LLAVE_ABRE", r"\{"),
    ("LLAVE_CIERRA", r"\}"),
]
REGEX = re.compile("|".join(f"(?P<{nombre}>{patron})" for nombre, patron in PATRONES))


@dataclass
class Token:
    tipo: str
    valor: object
    linea: int
    columna: int


def tokenizar(texto):
    """Devuelve la lista de tokens del texto. Termina siempre con un token FIN."""
    tokens = []
    linea, inicio_linea, pos = 1, 0, 0
    while pos < len(texto):
        m = REGEX.match(texto, pos)
        columna = pos - inicio_linea + 1
        if not m:
            caracter = texto[pos]
            if caracter == '"':
                raise ErrorLexico("texto sin comillas de cierre", linea, columna)
            raise ErrorLexico(f"carácter no reconocido '{caracter}'", linea, columna)
        tipo, valor = m.lastgroup, m.group()
        if tipo == "SALTO":
            linea += 1
            inicio_linea = m.end()
        elif tipo == "TEXTO":
            tokens.append(Token("TEXTO", valor[1:-1], linea, columna))
        elif tipo == "DURACION":
            tokens.append(Token("DURACION", int(valor[:-1]), linea, columna))
        elif tipo == "ENTERO":
            tokens.append(Token("ENTERO", int(valor), linea, columna))
        elif tipo == "PALABRA":
            if valor in PALABRAS_CLAVE:
                tokens.append(Token(valor.upper(), valor, linea, columna))
            elif valor in DIAS:
                tokens.append(Token("NOMBRE_DIA", valor, linea, columna))
            else:
                tokens.append(Token("IDENTIFICADOR", valor, linea, columna))
        elif tipo in ("LLAVE_ABRE", "LLAVE_CIERRA"):
            tokens.append(Token(tipo, valor, linea, columna))
        pos = m.end()
    tokens.append(Token("FIN", None, linea, pos - inicio_linea + 1))
    return tokens
