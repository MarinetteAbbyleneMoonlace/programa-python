# programa-python
Fase 5 – Evaluación Final POA (UNAD, Fundamentos de Programación 213022). Programa en Python que cuenta los títulos de una videoteca digital con calificación ≥ umbral y año ≥ año límite, usando matrices, ciclos for/while, validación de datos y funciones.


# Videoteca digital: conteo de títulos populares y actuales

**Fase 5 – Evaluación Final POA · Problema 4**
Curso: Fundamentos de Programación (213022) Universidad Nacional Abierta y a Distancia (UNAD)
Programa: Ingeniería de Sistemas · Grupo 213022_874
Estudiante: Marinette Anne Velandia Mateus

## Descripción del problema

Una videoteca digital guarda su catálogo en una matriz con el formato
`[Título, Año de lanzamiento, Calificación (1 a 10), Género]`.
El programa cuenta cuántos títulos cumplen **simultáneamente** dos criterios:

1. Calificación **mayor o igual** a un umbral definido (por defecto, `8.0`).
2. Año de lanzamiento **mayor o igual** a un año límite establecido (por defecto, `2015`).

Después del informe inicial, el usuario puede consultar de nuevo con otros criterios; los datos digitados se validan.

## Ejemplo de salida (criterios iniciales)

```text
--- RESULTADO DE LA CONSULTA ---
Criterio 1: calificación >= 8.0
Criterio 2: año de lanzamiento >= 2015

Títulos que cumplen ambos criterios:
  - Parasite (2019, calificación 8.5)
  - Coco (2017, calificación 8.4)
  - Dune (2021, calificación 8.0)
  - Mad Max: Fury Road (2015, calificación 8.1)
----------------------------------------------------------------
TOTAL DE TÍTULOS QUE CUMPLEN AMBOS CRITERIOS: 4
```

## Funciones principales

| Función | Descripción |
|---|---|
| `crear_catalogo()` | Crea la matriz con 10 títulos. |
| `cumple_criterios(titulo, umbral, anio_limite)` | Devuelve `True` si el título cumple ambos criterios. |
| `contar_titulos(catalogo, umbral, anio_limite)` | **Cuenta** los títulos que cumplen ambos criterios (función del enunciado). |
| `obtener_titulos(catalogo, umbral, anio_limite)` | Devuelve las filas que cumplen, para mostrar el detalle. |
| `mostrar_catalogo(catalogo)` / `mostrar_resultado(...)` | Procedimientos de salida. |
| `leer_decimal`, `leer_entero`, `leer_si_no` | Lectura de datos con validación (ciclos `while`). |
| `main()` | Programa principal. |

## Estructura del repositorio

```text
.
├── README.md
├── Problema_04_MarinetteVelandia.py   # solución del problema 4
├── pruebas_problema_04.py             # 16 casos de prueba
└── docs/
    ├── diagrama_flujo_principal.png
    └── diagrama_flujo_contar_titulos.png
```

## Estructuras utilizadas

Matriz (lista de listas) · selección `if` / `if-else` · ciclo `for` con contador · ciclos `while` con validación y centinela · manejo de excepciones `try/except` · funciones con parámetros y retorno.
