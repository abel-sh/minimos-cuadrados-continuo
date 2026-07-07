"""
reporte.py — IMPRESIÓN genérica de resultados.

Imprime los resultados que son UNIVERSALES (valen para CUALQUIER función):
matriz A, condición κ(A), vector B, coeficientes, φ*(x) y error E.

Este archivo NO sabe nada de ningún problema concreto: no menciona
probabilidades, colas ni la gaussiana.
"""

SEPARADOR = "=" * 60


def _expresion_phi_star(coeficientes, bases_str):
    """
    Arma un texto legible de φ*(x) = a₁·φ₁ + a₂·φ₂ + ...

    Usa como nombres de las bases las etiquetas que vengan en bases_str
    (por ejemplo "{1, x², x⁴}"); si no coinciden en cantidad, usa φ₁, φ₂...
    """
    # Sacamos las etiquetas de dentro de las llaves: "{1, x², x⁴}" -> ["1","x²","x⁴"]
    etiquetas = [t.strip() for t in bases_str.strip("{} ").split(",")]
    if len(etiquetas) != len(coeficientes):
        etiquetas = [f"φ{k+1}" for k in range(len(coeficientes))]

    terminos = []
    for a, phi in zip(coeficientes, etiquetas):
        terminos.append(f"({a:+.6f})·{phi}")
    return "φ*(x) = " + " ".join(terminos)


def imprimir_resultado(resultado, nombre_funcion, intervalo, bases_str):
    """
    Imprime de forma genérica los resultados de aproximacion_continua:
    matriz A, número de condición, vector B, coeficientes, φ*(x) y error E.
    Sirve para CUALQUIER problema. No contiene texto específico de ningún ejemplo.
    """
    a, b = intervalo
    coeficientes = resultado['coeficientes']

    # ── Encabezado ────────────────────────────────────────────
    print(SEPARADOR)
    print("APROXIMACIÓN POR MÍNIMOS CUADRADOS CONTINUA")
    print(SEPARADOR)
    print(f"Función a aproximar : f(x) = {nombre_funcion}")
    print(f"Intervalo           : [{a}, {b}]")
    print(f"Base de funciones   : {bases_str}")
    print()

    # ── PASO 2: matriz A + κ(A) ───────────────────────────────
    print(SEPARADOR)
    print("PASO 2 — Matriz A del sistema:  A[i][j] = ⟨φᵢ,φⱼ⟩")
    print(SEPARADOR)
    A = resultado['matriz_A']
    n = A.shape[0]
    for i in range(n):
        for j in range(n):
            print(f"  A[{i+1}][{j+1}] = ⟨φ{i+1},φ{j+1}⟩ = {A[i][j]: .6f}")
    print("\n  Matriz A completa:")
    print(A)
    print(f"\n  Número de condición κ(A) = {resultado['condicion_A']:.6f}")
    print()

    # ── PASO 3: vector B ──────────────────────────────────────
    print(SEPARADOR)
    print("PASO 3 — Vector B del sistema:  B[j] = ⟨f,φⱼ⟩")
    print(SEPARADOR)
    B = resultado['vector_B']
    for j in range(n):
        print(f"  B[{j+1}] = ⟨f,φ{j+1}⟩ = {B[j]: .6f}")
    print("\n  Vector B completo:")
    print(B)
    print()

    # ── PASO 4: coeficientes y φ*(x) ──────────────────────────
    print(SEPARADOR)
    print("PASO 4 — Coeficientes (solución de A·X = B) y φ*(x)")
    print(SEPARADOR)
    for k, a_k in enumerate(coeficientes):
        print(f"  a{k+1} = {a_k: .6f}")
    print("\n  " + _expresion_phi_star(coeficientes, bases_str))
    print()

    # ── PASO 6-8: norma, suma y error E ───────────────────────
    print(SEPARADOR)
    print("PASO 6-8 — Error del método E")
    print(SEPARADOR)
    print(f"  ‖f‖²        = {resultado['norma_f_cuadrada']: .6f}")
    print(f"  Σᵢ aᵢ·Bᵢ    = {resultado['suma_ai_Bi']: .6f}")
    print(f"  E = √(max(0, ‖f‖² - Σᵢ aᵢ·Bᵢ)) = {resultado['error']: .6f}")
    print(SEPARADOR)
    print()
