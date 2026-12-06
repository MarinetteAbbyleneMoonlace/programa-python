# ˚ʚ♡ɞ˚˚ʚ♡ɞ˚˚ʚ♡ɞ˚˚ʚ♡ɞ˚˚ʚ♡ɞ˚˚ʚ♡ɞ˚˚ʚ♡ɞ˚˚ʚ♡ɞ˚
# Nombre del estudiante: Marinette Anne Velandia Mateus
# Grupo: 213022_874
# Programa: Ingeniería de Sistemas
# Curso: Fundamentos de Programación (213022)
# Actividad: Fase 5 - Evaluación Final POA
# Problema 4: Videoteca digital - Títulos populares y actuales
# ˚ʚ♡ɞ˚˚ʚ♡ɞ˚˚ʚ♡ɞ˚˚ʚ♡ɞ˚˚ʚ♡ɞ˚˚ʚ♡ɞ˚˚ʚ♡ɞ˚˚ʚ♡ɞ˚

# ---------------------------------------------------------------
# Constantes del programa
# ---------------------------------------------------------------

# Posiciones de cada dato dentro de una fila de la matriz
COL_TITULO = 0
COL_ANIO = 1
COL_CALIFICACION = 2
COL_GENERO = 3

# Criterios definidos para el informe inicial
UMBRAL_CALIFICACION = 8.0   # calificación mínima (escala de 1 a 10)
ANIO_LIMITE = 2015          # año de lanzamiento mínimo

# Rangos válidos para los datos que digita el usuario
CALIFICACION_MINIMA = 1.0
CALIFICACION_MAXIMA = 10.0
ANIO_MINIMO = 1888          # año de la primera película registrada
ANIO_MAXIMO = 2100

ANCHO_LINEA = 64


# ---------------------------------------------------------------
# Datos iniciales
# ---------------------------------------------------------------

def crear_catalogo():
    """Crea la matriz del catálogo de la videoteca digital.

    Cada fila tiene el formato:
    [Título, Año de lanzamiento, Calificación (1 a 10), Género]

    Retorna:
        list: matriz con 10 títulos (el enunciado exige al menos 7).
    """
    catalogo = [
        ["Parasite", 2019, 8.5, "Thriller"],
        ["Coco", 2017, 8.4, "Animación"],
        ["Dune", 2021, 8.0, "Ciencia ficción"],
        ["Mad Max: Fury Road", 2015, 8.1, "Acción"],
        ["Titanic", 1997, 9.0, "Romance"],
        ["El Padrino", 1972, 9.5, "Drama"],
        ["Cars 3", 2017, 6.9, "Animación"],
        ["Spider-Man: No Way Home", 2021, 7.9, "Acción"],
        ["Encanto", 2021, 7.2, "Animación"],
        ["Interestelar", 2014, 8.7, "Ciencia ficción"],
    ]
    return catalogo


# ---------------------------------------------------------------
# Módulos de lógica de negocio
# ---------------------------------------------------------------

def cumple_criterios(titulo, umbral, anio_limite):
    """Indica si un título cumple simultáneamente los dos criterios.

    Parámetros:
        titulo (list): fila [Título, Año, Calificación, Género].
        umbral (float): calificación mínima aceptada (>=).
        anio_limite (int): año de lanzamiento mínimo aceptado (>=).

    Retorna:
        bool: True si calificación >= umbral Y año >= anio_limite.
    """
    calificacion_ok = titulo[COL_CALIFICACION] >= umbral
    anio_ok = titulo[COL_ANIO] >= anio_limite
    return calificacion_ok and anio_ok


def contar_titulos(catalogo, umbral, anio_limite):
    """Cuenta los títulos del catálogo que cumplen ambos criterios.

    Recorre la matriz fila por fila con un ciclo for y acumula en un
    contador cada título que cumple.

    Retorna:
        int: cantidad de títulos que cumplen los dos criterios.
    """
    contador = 0
    for titulo in catalogo:
        if cumple_criterios(titulo, umbral, anio_limite):
            contador += 1
    return contador


def obtener_titulos(catalogo, umbral, anio_limite):
    """Devuelve la lista de filas del catálogo que cumplen ambos criterios.

    Se usa para mostrar el detalle de los títulos contados (verificación).
    """
    seleccionados = []
    for titulo in catalogo:
        if cumple_criterios(titulo, umbral, anio_limite):
            seleccionados.append(titulo)
    return seleccionados


# ---------------------------------------------------------------
# Módulos de salida (procedimientos)
# ---------------------------------------------------------------

def mostrar_catalogo(catalogo):
    """Imprime el catálogo completo en forma de tabla."""
    print("\n--- CATÁLOGO DE LA VIDEOTECA ---")
    print(f"{'N.º':<4}{'Título':<28}{'Año':<7}{'Calif.':<8}{'Género'}")
    print("-" * ANCHO_LINEA)
    for i in range(len(catalogo)):
        fila = catalogo[i]
        print(f"{i + 1:<4}{fila[COL_TITULO]:<28}{fila[COL_ANIO]:<7}"
              f"{fila[COL_CALIFICACION]:<8.1f}{fila[COL_GENERO]}")
    print("-" * ANCHO_LINEA)
    print(f"Total de títulos registrados: {len(catalogo)}")


def mostrar_resultado(catalogo, umbral, anio_limite):
    """Imprime el informe: criterios, detalle y total de títulos."""
    total = contar_titulos(catalogo, umbral, anio_limite)
    seleccionados = obtener_titulos(catalogo, umbral, anio_limite)

    print("\n--- RESULTADO DE LA CONSULTA ---")
    print(f"Criterio 1: calificación >= {umbral:.1f}")
    print(f"Criterio 2: año de lanzamiento >= {anio_limite}")
    if total > 0:
        print("\nTítulos que cumplen ambos criterios:")
        for titulo in seleccionados:
            print(f"  - {titulo[COL_TITULO]} "
                  f"({titulo[COL_ANIO]}, calificación "
                  f"{titulo[COL_CALIFICACION]:.1f})")
    else:
        print("\nNingún título cumple ambos criterios.")
    print("-" * ANCHO_LINEA)
    print(f"TOTAL DE TÍTULOS QUE CUMPLEN AMBOS CRITERIOS: {total}")


# ---------------------------------------------------------------
# Módulos de entrada de datos con validación
# ---------------------------------------------------------------

def leer_decimal(mensaje, minimo, maximo):
    """Pide un número decimal dentro de [minimo, maximo] hasta que sea válido.

    Acepta coma o punto como separador decimal.
    """
    while True:
        texto = input(mensaje).strip().replace(",", ".")
        try:
            valor = float(texto)
        except ValueError:
            print("  Dato no válido: escriba un número (ejemplo: 8.5).")
            continue
        if minimo <= valor <= maximo:
            return valor
        print(f"  Fuera de rango: debe estar entre {minimo} y {maximo}.")


def leer_entero(mensaje, minimo, maximo):
    """Pide un número entero dentro de [minimo, maximo] hasta que sea válido."""
    while True:
        texto = input(mensaje).strip()
        try:
            valor = int(texto)
        except ValueError:
            print("  Dato no válido: escriba un número entero (ejemplo: 2015).")
            continue
        if minimo <= valor <= maximo:
            return valor
        print(f"  Fuera de rango: debe estar entre {minimo} y {maximo}.")


def leer_si_no(mensaje):
    """Pregunta de respuesta cerrada. Retorna True para sí y False para no."""
    while True:
        respuesta = input(mensaje).strip().lower()
        if respuesta in ("s", "si", "sí"):
            return True
        if respuesta in ("n", "no"):
            return False
        print("  Responda con 's' (sí) o 'n' (no).")


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------

def main():
    """Ejecuta la herramienta de análisis del catálogo de la videoteca."""
    print("=" * ANCHO_LINEA)
    print(" VIDEOTECA DIGITAL - Títulos populares y actuales")
    print("=" * ANCHO_LINEA)

    catalogo = crear_catalogo()
    mostrar_catalogo(catalogo)

    # Informe inicial con los criterios definidos en las constantes
    umbral = UMBRAL_CALIFICACION
    anio_limite = ANIO_LIMITE
    mostrar_resultado(catalogo, umbral, anio_limite)

    # Repetición controlada por la decisión del usuario (centinela)
    while leer_si_no("\n¿Desea consultar con otros criterios? (s/n): "):
        umbral = leer_decimal(
            f"Calificación mínima ({CALIFICACION_MINIMA:.0f} a "
            f"{CALIFICACION_MAXIMA:.0f}): ",
            CALIFICACION_MINIMA, CALIFICACION_MAXIMA)
        anio_limite = leer_entero(
            f"Año límite de lanzamiento ({ANIO_MINIMO} a {ANIO_MAXIMO}): ",
            ANIO_MINIMO, ANIO_MAXIMO)
        mostrar_resultado(catalogo, umbral, anio_limite)

    print("\n¡Gracias por usar la herramienta de la videoteca digital!")


if __name__ == "__main__":
    main()
