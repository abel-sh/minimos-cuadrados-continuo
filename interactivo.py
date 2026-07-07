"""
interactivo.py — Front-end GENÉRICO interactivo de la herramienta.

Pide el problema POR CONSOLA (función, intervalo y base) y usa el mismo
motor genérico. Sirve para resolver CUALQUIER ejercicio nuevo SIN crear
archivos nuevos. NO contiene interpretación de ningún ejemplo: es 100% genérico.

Ejecutar con:  python interactivo.py
Ayuda:         python interactivo.py --help
"""

import argparse
import numpy as np

from metodo import aproximacion_continua
from reporte import imprimir_resultado
from visualizacion import graficar


# Entorno seguro y restringido para eval(): solo funciones matemáticas y x.
ENTORNO = {
    'sin': np.sin, 'cos': np.cos, 'tan': np.tan, 'exp': np.exp,
    'sqrt': np.sqrt, 'log': np.log, 'abs': np.abs,
    'pi': np.pi, 'e': np.e,
}


def crear_funcion(expresion):
    """Convierte 'exp(-x**2/2)' en una función f(x) evaluable en un entorno seguro."""
    return lambda x: eval(expresion, {'__builtins__': {}}, {**ENTORNO, 'x': x})


def leer_numero(mensaje):
    """Lee un número; acepta expresiones como 'pi' o '2*pi'."""
    return float(eval(input(mensaje), {'__builtins__': {}}, ENTORNO))


AYUDA = """\
Herramienta genérica de aproximación por mínimos cuadrados continua.

Sintaxis para escribir funciones (notación de Python, NO LaTeX):
  - Variable:   x
  - Potencias:  x**2   (DOS asteriscos, NO el símbolo ^)
  - Funciones:  sin(x), cos(x), exp(x), sqrt(x), log(x)
  - Constantes: pi, e
  - Producto explícito con *  (ej: 3*x)

Ejemplos:
  - Gaussiana:  exp(-x**2/2)/sqrt(2*pi)
  - Polinomio:  x**2 + 3*x - 1
  - Seno:       sin(x)
"""


def main():
    # 1. Parser con la ayuda de sintaxis. Si el usuario pasa --help, termina acá.
    parser = argparse.ArgumentParser(
        description=AYUDA,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.parse_args()

    # 2. Encabezado y tip de --help.
    print("=" * 60)
    print("HERRAMIENTA GENÉRICA — Mínimos Cuadrados Continua")
    print("=" * 60)
    print("Tip: ejecutá 'python interactivo.py --help' para ver la sintaxis.")
    print()

    # 3. Leer f(x).
    expr_f = input("Ingrese f(x): ")
    f = crear_funcion(expr_f)

    # 4. Leer el intervalo [a, b].
    a = leer_numero("Extremo inferior a: ")
    b = leer_numero("Extremo superior b: ")

    # 5. Leer las funciones base (una por línea, línea vacía termina).
    print("\nIngrese las funciones base una por línea (Enter vacío para terminar):")
    bases = []
    textos_base = []
    while True:
        expr = input(f"  φ{len(bases)+1}(x): ").strip()
        if expr == "":
            break
        bases.append(crear_funcion(expr))
        textos_base.append(expr)

    if not bases:
        print("No se ingresó ninguna función base. Fin.")
        return

    # 6. Motor genérico.
    resultado = aproximacion_continua(f, bases, (a, b))

    # 7. Reporte genérico (pasamos expr_f como nombre, para mostrar la fórmula real).
    bases_str = "{" + ", ".join(textos_base) + "}"
    imprimir_resultado(resultado, expr_f, (a, b), bases_str)

    # Opcional: ofrecer graficar f vs φ* (sin zonas: son específicas de la gaussiana).
    resp = input("¿Graficar f(x) vs φ*(x)? (s/n): ").strip().lower()
    if resp == "s":
        subtitulo = f"E = {resultado['error']:.5f} | κ(A) = {resultado['condicion_A']:.5f}"
        graficar(f, resultado['phi_star'], (a, b),
                 f"f(x) = {expr_f}  en [{a}, {b}]", subtitulo,
                 "interactivo.png")
        print("Gráfico guardado en interactivo.png")


if __name__ == "__main__":
    main()
