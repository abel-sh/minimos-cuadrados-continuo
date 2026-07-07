"""
ejemplo_gaussiana.py — APLICACIÓN: aproximación de la normal estándar.

Este archivo define el problema concreto (la gaussiana), usa las piezas
GENÉRICAS (metodo.py + reporte.py + visualizacion.py) y agrega la
interpretación ESPECÍFICA. TODA la parte de probabilidades / colas /
regla 68-95-99.7 vive ÚNICAMENTE aquí.

Ejecutar con:  python ejemplo_gaussiana.py
"""

import numpy as np
from scipy.integrate import quad

from metodo import aproximacion_continua
from reporte import imprimir_resultado
from visualizacion import graficar

SEP = "─" * 46


# ── 1) DEFINIR EL PROBLEMA (específico de esta aplicación) ────────────
f = lambda x: (1 / np.sqrt(2 * np.pi)) * np.exp(-x ** 2 / 2)
bases = [lambda x: 1 + 0 * x, lambda x: x ** 2, lambda x: x ** 4]
intervalo = (-3, 3)
bases_str = "{1, x², x⁴}"


def imprimir_motivo():
    """Imprime el motivo de elección del ejemplo (solo válido para la gaussiana)."""
    print(SEP)
    print("MOTIVO DE ELECCIÓN DEL EJEMPLO")
    print(SEP)
    print("f(x) es la densidad de la distribución normal estándar.")
    print()
    print("1) No tiene primitiva elemental: ∫e^(-x²/2)dx no se puede")
    print("   expresar con funciones elementales. Esto JUSTIFICA usar un")
    print("   método numérico de aproximación.")
    print("2) Al aproximarla por un polinomio, reemplazamos una función")
    print("   trascendente por algo trivial de integrar (como hacen las")
    print("   librerías matemáticas internamente con sin, cos, exp).")
    print("3) Aparece en toda la Informática: machine learning, detección")
    print("   de anomalías (regla 2σ / 3σ), teoría de la información.")
    print("4) Es función PAR, por eso la base es de funciones pares {1, x², x⁴}.")
    print("5) Se valida sola: las integrales de φ*(x) se comparan contra las")
    print("   probabilidades conocidas de la regla 68-95-99.7.")
    print()


def imprimir_tabla_puntual(phi_star):
    """Tabla comparativa puntual f(x) vs φ*(x) con error relativo porcentual."""
    print(SEP)
    print("TABLA COMPARATIVA (puntual)")
    print(SEP)
    print("  dif. % = |f(x) - φ*(x)| / |f(x)| × 100")
    print()
    print("    x      | f(x)      | φ*(x)     | dif. %")
    print("  ─────────+───────────+───────────+────────")
    for x in [-3.0, -1.5, 0.0, 1.5, 3.0]:
        fx = f(x)
        px = phi_star(x)
        dif = abs(fx - px) / abs(fx) * 100 if fx != 0 else 0.0
        print(f"   {x:5.1f}   |  {fx:.5f}  |  {px:.5f}  | {dif:5.2f}%")
    print()


def imprimir_probabilidades(phi_star):
    """Valida la herramienta comparando integrales de φ*(x) con probabilidades conocidas."""
    print(SEP)
    print("APLICACIÓN: CÁLCULO DE PROBABILIDADES (VALIDACIÓN)")
    print(SEP)
    print("  Las integrales de φ*(x) son probabilidades. Como los valores")
    print("  exactos son conocidos, esta tabla DEMUESTRA que calcula bien:")
    print()
    print("  Rango       | ∫f(x)dx exacta | ∫φ*(x)dx aprox | dif. %")
    print("  ────────────+────────────────+────────────────+───────")
    exactas = {(-1, 1): 0.68269, (-2, 2): 0.95450, (-3, 3): 0.99730}
    for (a, b), exacta in exactas.items():
        aprox = quad(phi_star, a, b)[0]
        dif = abs(exacta - aprox) / abs(exacta) * 100
        print(f"  [{a:2d}, {b:2d}]    |    {exacta:.5f}     |    {aprox:.5f}     | {dif:5.2f}%")
    print()
    print("  Interpretación:")
    print("  P(-1≤X≤1) ≈ 68.27% → regla del 68% en machine learning")
    print("  P(-2≤X≤2) ≈ 95.45% → regla del 95% en detección de anomalías")
    print("  P(-3≤X≤3) ≈ 99.73% → regla del 99.7% en control de calidad")
    print()
    print("  NOTA (análisis honesto): un polinomio de grado 4 ajusta bien la")
    print("  campana en el centro pero se degrada en las colas, donde la")
    print("  gaussiana tiende a 0 y el polinomio tiende a ±∞.")
    print()


def main():
    # ── 2) MOTOR + REPORTE genéricos ──────────────────────────────────
    imprimir_motivo()
    resultado = aproximacion_continua(f, bases, intervalo)
    imprimir_resultado(resultado, "normal estándar", intervalo, bases_str)

    phi_star = resultado['phi_star']
    coef = resultado['coeficientes']
    error = resultado['error']
    condicion = resultado['condicion_A']

    # ── 3) INTERPRETACIÓN ESPECÍFICA (solo válida para la gaussiana) ──
    imprimir_tabla_puntual(phi_star)
    imprimir_probabilidades(phi_star)

    # Gráfico con zonas sombreadas específicas de la gaussiana.
    expr = (f"φ*(x) = {coef[0]:.5f} + {coef[1]:.5f}·x² + {coef[2]:.5f}·x⁴")
    subtitulo = f"{expr} | E = {error:.5f} | κ(A) = {condicion:.5f}"
    zonas = [
        (-1, 1, "green", "68.27%"),
        (-2, 2, "gold", "95.45%"),
        (-3, 3, "lightcoral", "99.73%"),
    ]
    graficar(f, phi_star, intervalo,
             "Distribución Normal en [-3,3]", subtitulo,
             "ejemplo.png", zonas=zonas)

    # ── RESUMEN FINAL ─────────────────────────────────────────────────
    print(SEP)
    print("RESUMEN FINAL")
    print(SEP)
    print(f"  Ejemplo — Normal estándar:  E = {error:.5f}")
    print(f"  Condición κ(A):             {condicion:.5f}")
    print("  Gráfico guardado:           ejemplo.png")
    print(SEP)


if __name__ == "__main__":
    main()
