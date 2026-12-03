"""Árbol que produce el analizador sintáctico (sintaxis abstracta de RutiLang)."""
from dataclasses import dataclass, field


@dataclass
class Ejercicio:
    nombre: str
    series: int
    reps: int
    descanso: int | None
    linea: int
    columna: int


@dataclass
class Dia:
    nombre: str
    ejercicios: list[Ejercicio] = field(default_factory=list)
    linea: int = 0
    columna: int = 0


@dataclass
class Rutina:
    nombre: str
    dias: list[Dia] = field(default_factory=list)
    linea: int = 0
    columna: int = 0
