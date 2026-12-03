# Semántica de RutiLang (v0.2)

La semántica dice qué significa cada construcción y qué reglas debe cumplir para que la rutina sea válida. Las reglas de esta sección no las revisa la gramática; las revisa el validador semántico (`src/rutilang/validador.py`).

## Significado de cada construcción

| Construcción | Significado | Ejemplo |
|---|---|---|
| `rutina "N" { ... }` | Define un plan de entrenamiento llamado N, formado por los días que contiene. | `rutina "Fuerza basica" { ... }` |
| `dia D { ... }` | Indica que los ejercicios del bloque se hacen el día D de la semana, en el orden escrito. | `dia lunes { ... }` |
| `ejercicio "E" series S reps R` | El ejercicio E se hace en S series de R repeticiones cada una. | `ejercicio "Sentadilla" series 4 reps 8` |
| `descanso Ns` | Después de cada serie del ejercicio se descansan N segundos. Si no se escribe, el descanso queda libre. | `descanso 90s` |
| `# texto` | Comentario para quien lee el archivo; el programa lo ignora. | `# semana 1` |

## Reglas semánticas

| Regla | Si no se cumple | Ejemplo de mensaje |
|---|---|---|
| S1. Un día no puede repetirse dentro de una rutina | Error semántico en la línea del segundo día | `el día 'lunes' está repetido (ya aparece en la línea 2)` |
| S2. Las series deben ser mayores que 0 | Error en la línea del ejercicio | `las series de 'Sentadilla' deben ser mayores que 0` |
| S3. Las repeticiones deben ser mayores que 0 | Error en la línea del ejercicio | `las repeticiones de 'Sentadilla' deben ser mayores que 0` |
| S4. El descanso, si se escribe, debe ser mayor que 0 | Error en la línea del ejercicio | `el descanso de 'Sentadilla' debe ser mayor que 0` |
| S5. Los nombres de la rutina y de los ejercicios no pueden estar vacíos | Error en la línea del elemento | `el nombre del ejercicio no puede estar vacío` |

El validador revisa toda la rutina y reporta **todos** los errores semánticos a la vez, no solo el primero.

## Cómo se procesa un archivo

1. **Análisis léxico** (`lexer.py`): convierte el texto en tokens. Detecta caracteres no reconocidos y textos sin cerrar.
2. **Análisis sintáctico** (`parser.py`): revisa que los tokens sigan la gramática y construye el árbol (Rutina, Día, Ejercicio). Se hizo un analizador propio por descenso recursivo en Python, con una función por regla de la gramática.
3. **Validación semántica** (`validador.py`): aplica las reglas S1 a S5.

Los errores léxicos y sintácticos detienen el análisis en el primer error; todos indican línea y columna.
