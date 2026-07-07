"""
visualizacion.py — Gráfico genérico f(x) vs φ*(x).

La parte GENÉRICA (dos curvas, grilla, leyenda) vive acá. Las zonas
sombreadas de probabilidad (68/95/99.7) son específicas de la gaussiana:
se pasan como parámetro opcional 'zonas' para no ensuciar la función genérica.
"""

import numpy as np
import matplotlib
matplotlib.use("Agg")   # backend sin ventana: guarda la imagen a archivo
import matplotlib.pyplot as plt


def graficar(f, phi_star, intervalo, titulo, subtitulo, nombre_archivo,
             zonas=None):
    """
    Dibuja f(x) vs φ*(x) en el intervalo dado y guarda la imagen.

    Parámetros:
    - f, phi_star : funciones a comparar (callables)
    - intervalo   : tupla (a, b)
    - titulo      : título del gráfico
    - subtitulo   : subtítulo (expresión de φ*, E, κ(A))
    - nombre_archivo : archivo de salida (ej. "ejemplo.png")
    - zonas       : lista opcional de (x0, x1, color, etiqueta) para sombrear.
                    Es específica de cada aplicación (por defecto None).
    """
    a, b = intervalo
    x = np.linspace(a, b, 400)          # 400 puntos para curvas suaves

    fig, ax = plt.subplots(figsize=(9, 6))

    # Zonas sombreadas (opcionales, específicas de la aplicación).
    if zonas:
        for x0, x1, color, etiqueta in zonas:
            ax.axvspan(x0, x1, color=color, alpha=0.15, label=etiqueta)

    # Dos curvas: f(x) en rojo continuo, φ*(x) en azul punteado.
    ax.plot(x, [f(xi) for xi in x], "r-", linewidth=2, label="f(x)")
    ax.plot(x, [phi_star(xi) for xi in x], "b--", linewidth=2, label="φ*(x)")

    # Título, subtítulo, ejes, grilla y leyenda.
    ax.set_title(titulo, fontsize=13, fontweight="bold")
    fig.suptitle("")                      # evita superponer suptitle vacío
    ax.text(0.5, 1.02, subtitulo, transform=ax.transAxes,
            ha="center", va="bottom", fontsize=9)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.grid(True, linestyle=":", alpha=0.6)
    ax.legend(loc="best")

    fig.tight_layout()
    fig.savefig(nombre_archivo, dpi=120)
    plt.close(fig)
