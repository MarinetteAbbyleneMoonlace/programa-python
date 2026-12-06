# ˚ʚ♡ɞ˚˚ʚ♡ɞ˚˚ʚ♡ɞ˚˚ʚ♡ɞ˚˚ʚ♡ɞ˚˚ʚ♡ɞ˚˚ʚ♡ɞ˚˚ʚ♡ɞ˚
# Nombre del estudiante: Marinette Anne Velandia Mateus
# Grupo: 213022_874
# Curso: Fundamentos de Programación (213022) - Fase 5
# Archivo: pruebas de la solución del problema 4 (videoteca digital)
# Uso: python pruebas_problema_04.py
# ˚ʚ♡ɞ˚˚ʚ♡ɞ˚˚ʚ♡ɞ˚˚ʚ♡ɞ˚˚ʚ♡ɞ˚˚ʚ♡ɞ˚˚ʚ♡ɞ˚˚ʚ♡ɞ˚

import builtins
import contextlib
import io

import Problema_04_MarinetteVelandia as videoteca

aprobadas = 0
total = 0


def verificar(numero, tipo, descripcion, esperado, obtenido):
    """Compara el resultado esperado con el obtenido e imprime el veredicto."""
    global aprobadas, total
    total += 1
    correcto = esperado == obtenido
    if correcto:
        aprobadas += 1
    estado = "OK " if correcto else "FALLA"
    print(f"[{estado}] Caso {numero:>2} ({tipo}): {descripcion}")
    print(f"           esperado={esperado!r}  obtenido={obtenido!r}")


def con_entradas(funcion, *argumentos, entradas):
    """Ejecuta una función de lectura simulando lo que digita el usuario.

    Retorna el valor leído y la cantidad de veces que se pidió el dato.
    """
    pendientes = list(entradas)
    peticiones = []

    def entrada_simulada(mensaje=""):
        peticiones.append(mensaje)
        return pendientes.pop(0)

    original = builtins.input
    builtins.input = entrada_simulada
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            valor = funcion(*argumentos)
    finally:
        builtins.input = original
    return valor, len(peticiones)


catalogo = videoteca.crear_catalogo()
fila = {f[videoteca.COL_TITULO]: f for f in catalogo}

# --- Casos sobre la matriz y el conteo -------------------------------
verificar(1, "Normal", "Matriz con al menos 7 títulos", True, len(catalogo) >= 7)
verificar(2, "Normal", "Conteo con criterios definidos (8.0 y 2015)", 4,
          videoteca.contar_titulos(catalogo, 8.0, 2015))
verificar(3, "Borde", "Calificación igual al umbral (Dune 8.0 >= 8.0)", True,
          videoteca.cumple_criterios(fila["Dune"], 8.0, 2015))
verificar(4, "Borde", "Año igual al límite (Mad Max 2015 >= 2015)", True,
          videoteca.cumple_criterios(fila["Mad Max: Fury Road"], 8.0, 2015))
verificar(5, "Borde", "Calificación apenas menor (Spider-Man 7.9 < 8.0)", False,
          videoteca.cumple_criterios(fila["Spider-Man: No Way Home"], 8.0, 2015))
verificar(6, "Borde", "Año apenas menor (Interestelar 2014 < 2015)", False,
          videoteca.cumple_criterios(fila["Interestelar"], 8.0, 2015))
verificar(7, "Normal", "Solo cumple calificación (El Padrino 9.5, 1972)", False,
          videoteca.cumple_criterios(fila["El Padrino"], 8.0, 2015))
verificar(8, "Normal", "Solo cumple año (Cars 3, 2017, 6.9)", False,
          videoteca.cumple_criterios(fila["Cars 3"], 8.0, 2015))
verificar(9, "Borde", "Criterios mínimos (1.0 y 1888): cumplen todos", 10,
          videoteca.contar_titulos(catalogo, 1.0, 1888))
verificar(10, "Borde", "Criterios máximos (10.0 y 2100): no cumple ninguno", 0,
          videoteca.contar_titulos(catalogo, 10.0, 2100))
verificar(11, "Borde", "Catálogo vacío", 0,
          videoteca.contar_titulos([], 8.0, 2015))
verificar(12, "Normal", "Otros criterios (8.5 y 2017)", 1,
          videoteca.contar_titulos(catalogo, 8.5, 2017))
verificar(13, "Normal", "Coherencia: conteo = cantidad de títulos listados", True,
          videoteca.contar_titulos(catalogo, 8.0, 2015)
          == len(videoteca.obtener_titulos(catalogo, 8.0, 2015)))

# --- Casos sobre la validación de datos ------------------------------
valor, veces = con_entradas(videoteca.leer_decimal, "Calif: ", 1.0, 10.0,
                            entradas=["abc", "11", "8,5"])
verificar(14, "Borde", "Calificación: texto, fuera de rango y coma decimal",
          (8.5, 3), (valor, veces))
valor, veces = con_entradas(videoteca.leer_entero, "Año: ", 1888, 2100,
                            entradas=["dos mil", "1500", "2017"])
verificar(15, "Borde", "Año: texto, fuera de rango y valor válido",
          (2017, 3), (valor, veces))
valor, veces = con_entradas(videoteca.leer_si_no, "¿Otra? ",
                            entradas=["x", "SI"])
verificar(16, "Borde", "Respuesta s/n: valor inválido y luego «SI»",
          (True, 2), (valor, veces))

print("-" * 60)
print(f"Resumen: {aprobadas} de {total} casos aprobados.")
