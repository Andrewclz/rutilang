"""Analizador sintáctico de RutiLang (descenso recursivo).

Sigue la gramática de docs/gramatica.ebnf: una función por regla.
"""
from .errores import ErrorSintactico
from .lexer import tokenizar
from .modelo import Dia, Ejercicio, Rutina

DESCRIPCION = {
    "RUTINA": "la palabra 'rutina'",
    "DIA": "la palabra 'dia'",
    "EJERCICIO": "la palabra 'ejercicio'",
    "SERIES": "la palabra 'series'",
    "REPS": "la palabra 'reps'",
    "TEXTO": "un nombre entre comillas",
    "ENTERO": "un número entero",
    "DURACION": "una duración como 60s",
    "NOMBRE_DIA": "un día de la semana (lunes a domingo, sin acentos)",
    "LLAVE_ABRE": "'{'",
    "LLAVE_CIERRA": "'}'",
}


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    @property
    def actual(self):
        return self.tokens[self.pos]

    def consumir(self, tipo):
        token = self.actual
        if token.tipo != tipo:
            encontrado = "el final del archivo" if token.tipo == "FIN" else f"'{token.valor}'"
            raise ErrorSintactico(
                f"se esperaba {DESCRIPCION.get(tipo, tipo)} y se encontró {encontrado}",
                token.linea, token.columna,
            )
        self.pos += 1
        return token

    # rutina = "rutina" TEXTO "{" dia { dia } "}" ;
    def rutina(self):
        inicio = self.consumir("RUTINA")
        nombre = self.consumir("TEXTO").valor
        self.consumir("LLAVE_ABRE")
        rutina = Rutina(nombre, [self.dia()], inicio.linea, inicio.columna)
        while self.actual.tipo == "DIA":
            rutina.dias.append(self.dia())
        self.consumir("LLAVE_CIERRA")
        self.consumir("FIN")
        return rutina

    # dia = "dia" NOMBRE_DIA "{" ejercicio { ejercicio } "}" ;
    def dia(self):
        inicio = self.consumir("DIA")
        nombre = self.consumir("NOMBRE_DIA").valor
        self.consumir("LLAVE_ABRE")
        dia = Dia(nombre, [self.ejercicio()], inicio.linea, inicio.columna)
        while self.actual.tipo == "EJERCICIO":
            dia.ejercicios.append(self.ejercicio())
        self.consumir("LLAVE_CIERRA")
        return dia

    # ejercicio = "ejercicio" TEXTO "series" ENTERO "reps" ENTERO [ "descanso" DURACION ] ;
    def ejercicio(self):
        inicio = self.consumir("EJERCICIO")
        nombre = self.consumir("TEXTO").valor
        self.consumir("SERIES")
        series = self.consumir("ENTERO").valor
        self.consumir("REPS")
        reps = self.consumir("ENTERO").valor
        descanso = None
        if self.actual.tipo == "DESCANSO":
            self.pos += 1
            descanso = self.consumir("DURACION").valor
        return Ejercicio(nombre, series, reps, descanso, inicio.linea, inicio.columna)


def analizar(texto):
    """Analiza el texto (léxico y sintáctico) y devuelve el árbol Rutina."""
    tokens = tokenizar(texto)
    if tokens[0].tipo == "FIN":
        raise ErrorSintactico("Archivo vacío", 1, 1)
    return Parser(tokens).rutina()


