"""RutiLang: lenguaje de dominio específico para describir rutinas de ejercicio."""
from .errores import ErrorLexico, ErrorSemantico, ErrorSintactico, RutiLangError
from .lexer import tokenizar
from .parser import analizar
from .validador import validar

__version__ = "0.2.0"
__all__ = ["tokenizar", "analizar", "validar",
           "RutiLangError", "ErrorLexico", "ErrorSintactico", "ErrorSemantico"]
