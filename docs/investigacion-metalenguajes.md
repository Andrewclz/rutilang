# Investigación de metalenguajes existentes (HU-01)

Se investigaron cinco metalenguajes. Los números entre corchetes remiten a las fuentes del final de este documento.

| Metalenguaje | Para qué sirve | Ejemplo | Qué tomamos para RutiLang | Qué descartamos |
|------------------|-------------------------|-------------------|------------------------|-------------------|
| SQL [1][2] | Lenguaje estándar para bases de datos relacionales (norma ISO/IEC 9075, con edición vigente de 2023). Es esencialmente declarativo y tiene algunos elementos procedurales. | `SELECT nombre FROM alumnos WHERE edad > 18;` | Palabras clave legibles y un estilo declarativo: se dice *qué* se quiere, no *cómo* se hace. | Cláusulas largas y palabras clave en mayúsculas. |
| XML [3] | Describir documentos con estructura propia; la especificación XML 1.0 de W3C es una Recomendación (quinta edición, 2008). | `<dia nombre="lunes"><ejercicio nombre="Sentadilla"/></dia>` | La jerarquía anidada: rutina contiene días y cada día contiene ejercicios. | Etiquetas de cierre repetidas, que alargan el texto. |
| JSON Schema [4] | Describir y validar la estructura de documentos JSON mediante palabras clave que imponen reglas. | `{"type": "integer", "minimum": 1}` | La idea de reglas de validación separadas de la estructura (tipo y valor mínimo), que usaremos en el validador. | Muchas llaves y comillas en cada línea. |
| ANTLR [5][6] | Generador de analizadores: a partir de una gramática produce un analizador para leer, procesar o traducir texto estructurado. La gramática va en archivos `.g4`. | `rutina : 'rutina' TEXTO '{' dia+ '}' ;` | Separar el análisis léxico (palabras y símbolos) del sintáctico (estructura), y definir una gramática formal. | Queda pendiente decidir si se usa la herramienta o un analizador propio. |
| Regex [7] | Describir patrones de texto; en Python se usan con el módulo `re`. | `[0-9]+` | Patrones para reconocer tokens como números, textos y nombres de día en el analizador léxico. | Su sintaxis compacta, difícil de leer para el usuario final. |

**Decisiones de diseño que salen de la investigación**

- RutiLang es declarativo: el archivo describe la rutina y no instrucciones paso a paso.
- Usa bloques anidados con llaves (rutina, día, ejercicio) en lugar de etiquetas de cierre.
- Las palabras clave son legibles, en español, en minúsculas y sin acentos.
- Las reglas de validación (mínimos, días repetidos) se definen aparte de la gramática, como en JSON Schema.
- La gramática se escribe en EBNF y separa los tokens (léxico) de la estructura (sintaxis), como en ANTLR.

## Fuentes

Todas las fuentes se consultaron el 24 de noviembre de 2026.

1. ANSI. "The SQL Standard – ISO/IEC 9075:2023 (ANSI X3.135)". https://blog.ansi.org/sql-standard-iso-iec-9075-2023-ansi-x3-135/
2. Wikipedia. "SQL". https://wikipedia.com/wiki/SQL
3. W3C. "Extensible Markup Language (XML) 1.0 (Fifth Edition)", Recomendación del 26 de noviembre de 2008. https://www.w3.org/TR/xml/
4. IETF. "JSON Schema Validation" (Internet-Draft, junio de 2022). https://datatracker.ietf.org/doc/html/draft-bhutton-json-schema-validation
5. ANTLR. Repositorio oficial. https://github.com/antlr/antlr4
6. ANTLR. "Grammar Structure" (doc/grammars.md). https://github.com/antlr/antlr4/blob/master/doc/grammars.md
7. Python Software Foundation. "re — Regular expression operations". https://docs.python.org/3/library/re.html
