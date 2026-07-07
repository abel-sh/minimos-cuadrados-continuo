"""
metodo.py — MOTOR genérico de aproximación por mínimos cuadrados continuos.

Este archivo NO sabe nada de ningún problema concreto: funciona igual con
una gaussiana, un coseno o una parábola. Solo hace cuentas y devuelve un
diccionario con los resultados. NO imprime nada.
"""

import numpy as np
from scipy.integrate import quad


def aproximacion_continua(f, bases, intervalo, w=None):
    """
    Motor genérico de aproximación por mínimos cuadrados continuos.

    Parámetros:
    - f: función a aproximar (callable) — cualquier función
    - bases: lista de funciones base — cualquier cantidad
    - intervalo: tupla (a, b) — cualquier intervalo
    - w: función peso (callable), por defecto w(x)=1

    Retorna diccionario con:
    - 'coeficientes': lista [a₁, a₂, ..., aₙ]
    - 'error': valor E del error del método
    - 'phi_star': función φ*(x) evaluable
    - 'matriz_A': numpy array
    - 'vector_B': numpy array
    - 'norma_f_cuadrada': valor de ‖f‖²  (calculado CON peso w)
    - 'suma_ai_Bi': valor de Σᵢ aᵢ·⟨f,φᵢ⟩
    - 'condicion_A': número de condición κ(A)
    """

    # PASO 1: Definir función peso. Si no se provee, w(x) = 1.
    if w is None:
        w = lambda x: 1.0

    a, b = intervalo          # extremos del intervalo de integración
    n = len(bases)            # cantidad de funciones base

    # PASO 2: Construir la matriz A del sistema de ecuaciones normales.
    #         A[i][j] = ⟨φᵢ,φⱼ⟩ = ∫ φᵢ(x)·φⱼ(x)·w(x) dx
    #         Aprovechamos la simetría A[i][j] = A[j][i] para calcular la mitad.
    matriz_A = np.zeros((n, n))
    for i in range(n):
        for j in range(i, n):
            integrando = lambda x, i=i, j=j: bases[i](x) * bases[j](x) * w(x)
            valor = quad(integrando, a, b)[0]   # quad devuelve (valor, error): tomamos [0]
            matriz_A[i][j] = valor
            matriz_A[j][i] = valor              # simetría

    # PASO 3: Construir el vector B.
    #         B[j] = ⟨f,φⱼ⟩ = ∫ f(x)·φⱼ(x)·w(x) dx
    vector_B = np.zeros(n)
    for j in range(n):
        integrando = lambda x, j=j: f(x) * bases[j](x) * w(x)
        vector_B[j] = quad(integrando, a, b)[0]

    # PASO 4: Resolver el sistema lineal A·X = B.
    coeficientes = np.linalg.solve(matriz_A, vector_B)

    # PASO 5: Construir φ*(x) = a₁·φ₁(x) + ... + aₙ·φₙ(x).
    def phi_star(x):
        return sum(coeficientes[k] * bases[k](x) for k in range(n))

    # PASO 6: Calcular la norma al cuadrado ‖f‖² = ∫ [f(x)]²·w(x) dx  (¡CON PESO!).
    norma_f_cuadrada = quad(lambda x: f(x) ** 2 * w(x), a, b)[0]

    # PASO 7: Calcular Σᵢ aᵢ·Bᵢ  (Bᵢ = ⟨f,φᵢ⟩).
    suma_ai_Bi = sum(coeficientes[k] * vector_B[k] for k in range(n))

    # PASO 8: Error del método E = √( max(0, ‖f‖² - Σᵢ aᵢ·Bᵢ) ).
    #         El max(0, ...) evita NaN por un negativo minúsculo de la integración.
    error = np.sqrt(max(0.0, norma_f_cuadrada - suma_ai_Bi))

    # PASO 9: Número de condición κ(A).
    condicion_A = np.linalg.cond(matriz_A)

    return {
        'coeficientes': list(coeficientes),
        'error': error,
        'phi_star': phi_star,
        'matriz_A': matriz_A,
        'vector_B': vector_B,
        'norma_f_cuadrada': norma_f_cuadrada,
        'suma_ai_Bi': suma_ai_Bi,
        'condicion_A': condicion_A,
    }
