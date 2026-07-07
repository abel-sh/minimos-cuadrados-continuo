# Herramienta genérica de Aproximación por Mínimos Cuadrados Continua

Herramienta en Python para aproximar **cualquier** función continua `f(x)` por
una combinación lineal de funciones base `{φ₁, φ₂, ..., φₙ}` en **cualquier**
intervalo `[a, b]`, usando el método de mínimos cuadrados continuo (producto
escalar con integrales).

## Separación de responsabilidades (motor / reporte / aplicación)

El proyecto separa de forma estricta lo **genérico** de lo **específico**:

- **Genérico (reutilizable tal cual para cualquier ejercicio):**
  - `metodo.py` — el MOTOR: arma la matriz `A`, el vector `B`, resuelve el
    sistema, calcula φ*(x), el error `E` y la condición `κ(A)`. No imprime nada.
  - `reporte.py` — la IMPRESIÓN de los resultados universales (matriz, vector,
    coeficientes, error). No menciona ningún ejemplo concreto.
  - `visualizacion.py` — el GRÁFICO genérico `f(x)` vs `φ*(x)`.
  - `interactivo.py` — el front-end interactivo que pide el problema por consola.
- **Aplicación (sabe todo de un problema concreto):**
  - `ejemplo_gaussiana.py` — la gaussiana: define el problema, usa las piezas
    genéricas y agrega la interpretación de probabilidades (regla 68-95-99.7,
    colas). Esta parte específica vive **únicamente** aquí.

## Requisitos

- Python 3.8+
- numpy, scipy, matplotlib

## Instalación

```bash
pip install numpy scipy matplotlib
```

## Ejecución

**Ejemplo documentado (la gaussiana, con interpretación de probabilidades):**

```bash
python ejemplo_gaussiana.py
```

**Herramienta genérica interactiva (para cualquier ejercicio):**

```bash
python interactivo.py
python interactivo.py --help   # recordatorio de la sintaxis
```

## Archivos generados

- `ejemplo.png` — gráfico `f(x)` vs `φ*(x)` de la gaussiana (con zonas 68/95/99.7).
- `interactivo.png` — gráfico opcional que genera `interactivo.py`.

## Cómo resolver un ejercicio nuevo

**No hace falta crear archivos nuevos.** Para cualquier ejercicio distinto de
la gaussiana, ejecutá:

```bash
python interactivo.py
```

y tipeá por consola:

1. La función `f(x)` (notación de Python: `x**2`, `exp(-x**2/2)`, `sin(x)`...).
2. El intervalo `[a, b]` (acepta expresiones como `pi` o `2*pi`).
3. Las funciones base, una por línea (Enter vacío para terminar).

El motor (`metodo.py`) y el reporte (`reporte.py`) genéricos se reutilizan
solos, y **no se hereda ninguna interpretación específica de la gaussiana**.

> La entrada usa notación de Python, no LaTeX: LaTeX sirve para *mostrar*
> matemática, no para *ejecutarla*. Interpretarlo requeriría una dependencia
> extra (p. ej. sympy), lo que rompería la simplicidad de la herramienta.
