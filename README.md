# RutiLang

RutiLang es un lenguaje de dominio específico (DSL) para describir rutinas de ejercicio en archivos `.rut`: días de la semana, ejercicios, series, repeticiones y descanso. Un programa puede leer el archivo, validarlo y convertirlo a una tabla legible o a JSON.

Proyecto de equipo desarrollado con Scrum (Semana 0 y 4 sprints de 1 semana).

## Equipo

| Integrante | Matrícula | Rol Scrum (Sprint 1) |
|---|---|---|
| Andrew Neftalí Chaidez López | 24040127 | Scrum Master |
| Isaac Jasiel Herrera avila | 24040275 | Product Owner |
| Oscar Alejandro Bernal Petriz | 24040484 | Development Team |
| Alan Jesus Aguilar Verdugo | 24040737 | Development Team |

## Ejemplo

```text
rutina "Fuerza basica" {
  dia lunes {
    ejercicio "Sentadilla" series 4 reps 8 descanso 90s
    ejercicio "Press banca" series 3 reps 10 descanso 60s
  }
  dia jueves {
    ejercicio "Peso muerto" series 3 reps 5 descanso 120s
  }
}
```

## Requisitos

- Python 3.10 o superior (el flujo de GitHub Actions usa 3.12)
- Git

## Instalación

```bash
git clone <URL-del-repositorio>
cd rutilang
python -m venv .venv
source .venv/bin/activate        # En Windows: .venv\Scripts\activate
pip install -r requirements.txt   # instala pytest y el comando rutilang
```

## Usar RutiLang

```bash
rutilang examples/validos/ejemplo2_dos_dias.rut            # valida y muestra un resumen
rutilang examples/validos/ejemplo2_dos_dias.rut --validar  # solo dice si es válida
rutilang examples/validos/ejemplo2_dos_dias.rut --tokens   # también muestra los tokens
rutilang examples/invalidos/ejemplo6_series_cero.rut       # muestra el error con su línea
```

## Ejecutar las pruebas

```bash
pytest
```

## Estructura del proyecto

```text
rutilang/
├── docs/        Especificación, gramática, investigación y documentos Scrum
├── src/         Código fuente (paquete rutilang)
├── tests/       Pruebas automáticas
├── examples/    Ejemplos válidos e inválidos con resultado esperado
└── .github/     Flujo de GitHub Actions y plantilla de pull request
```

## Flujo de trabajo del equipo

1. Nadie sube cambios directo a `main`: cada cambio va en una rama propia (por ejemplo `feature/gramatica`).
2. Se abre un pull request y GitHub Actions ejecuta las pruebas automáticamente.
3. Un compañero revisa y aprueba el pull request antes de integrarlo.
4. Cada pull request cumple la Definition of Done (código funcional, pruebas, documentación actualizada y revisión de un compañero).

## Documentación

- [Especificación del lenguaje v0.1](docs/Especificacion_RutiLang_v0.1.pdf)
- [Gramática EBNF](docs/gramatica.ebnf)
- [Semántica](docs/semantica.md)
- [Investigación de metalenguajes](docs/investigacion-metalenguajes.md)
- [Semana 0: visión y backlog](docs/Semana0_RutiLang.pdf)
- [Sprint 1: Sprint Backlog y actas](docs/Sprint1_RutiLang.pdf)
- [Sprint 2: Sprint Backlog y actas](docs/Sprint2_RutiLang.pdf)

## Uso de IA

Se usa IA solo como apoyo y cada uso se registra aquí. En los Sprints 1 y 2 se usó Claude como apoyo para organizar los documentos, buscar fuentes y proponer la gramática, los ejemplos y el código del analizador; el equipo los revisó y puede explicar su contenido.
