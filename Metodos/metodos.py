import numpy as np
import sympy as sp

def _thomas(sub, diag, sup, rhs):
    """Resuelve un sistema tridiagonal A*x = rhs con el algoritmo de Thomas.

    sub  : subdiagonal (n-1)
    diag : diagonal principal (n)
    sup  : superdiagonal (n-1)
    rhs  : vector independiente (n)
    """
    n = len(diag)
    cp = np.empty(n - 1, dtype=float)
    dp = np.empty(n, dtype=float)

    cp[0] = sup[0] / diag[0]
    dp[0] = rhs[0] / diag[0]
    for i in range(1, n - 1):
        denom = diag[i] - sub[i - 1] * cp[i - 1]
        cp[i] = sup[i] / denom
        dp[i] = (rhs[i] - sub[i - 1] * dp[i - 1]) / denom
    dp[n - 1] = (rhs[n - 1] - sub[n - 2] * dp[n - 2]) / (diag[n - 1] - sub[n - 2] * cp[n - 2])

    x = np.empty(n, dtype=float)
    x[-1] = dp[-1]
    for i in range(n - 2, -1, -1):
        x[i] = dp[i] - cp[i] * x[i + 1]
    return x


def spline_cubico_natural(x, y):
    """Resuelve un spline cúbico natural para los puntos (x, y).

    Condiciones:
    - Interpola exactamente todos los puntos.
    - Continuidad de S, S' y S'' en nodos internos.
    - Natural: S''(x_0) = 0 y S''(x_n) = 0.

    Retorna un diccionario con los coeficientes por tramo:
        S_i(t) = a_i + b_i*(t-x_i) + c_i*(t-x_i)^2 + d_i*(t-x_i)^3
    para t en [x_i, x_{i+1}].
    """
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)

    orden = np.argsort(x)
    x, y = x[orden], y[orden]

    n = len(x) - 1
    if n < 1:
        raise ValueError("Se necesitan al menos 2 puntos para construir el spline.")
    h = np.diff(x)
    if np.any(h <= 0):
        raise ValueError("Los valores de x deben ser estrictamente crecientes (sin duplicados).")
    if n == 1:
        M = np.array([0.0, 0.0])
    else:
        diag = 2.0 * (h[:-1] + h[1:])
        sub = h[1:-1].copy()
        sup = h[1:-1].copy()
        rhs = 6.0 * ((y[2:] - y[1:-1]) / h[1:] - (y[1:-1] - y[:-2]) / h[:-1])
        M_interior = _thomas(sub, diag, sup, rhs)
        M = np.concatenate(([0.0], M_interior, [0.0]))

    a = y[:-1].copy()
    b = (y[1:] - y[:-1]) / h - h * (2.0 * M[:-1] + M[1:]) / 6.0
    c = M[:-1] / 2.0
    d = (M[1:] - M[:-1]) / (6.0 * h)

    return {"x": x, "y": y, "a": a, "b": b, "c": c, "d": d, "M": M, "n_tramos": n}





def minimos_cuadrados(x_vals, y_vals, decimales=4):
    """
    Ajusta una recta por mínimos cuadrados a un conjunto de puntos.

    Calcula los sumatorios con NumPy, resuelve las ecuaciones normales con SymPy
    para hallar y = a1*x + a0 e imprime la ecuación redondeada.

    Args:
    x_vals (list o np.ndarray): Valores en el eje x.
    y_vals (list o np.ndarray): Valores en el eje y.
    decimales (int): Decimales para mostrar la ecuación que son 4 por defecto.

    Returns:
    list[float]: Coeficientes [a0, a1].

    Example:
    >>> minimos_cuadrados([1, 2, 3, 4], [2, 3, 5, 6])
    y = (1.4)*x + (0.5)
    [0.5, 1.4]
    
    """
    x = np.asarray(x_vals, dtype=float)
    y = np.asarray(y_vals, dtype=float)
    n = len(x)

    if n != len(y) or n < 2:
        raise ValueError("Se necesitan al menos 2 puntos y listas de igual longitud.")

  
    sum_x = np.sum(x)
    sum_y = np.sum(y)
    sum_x2 = np.sum(x * x)
    sum_xy = np.sum(x * y)

    
    a0, a1 = sp.symbols("a0 a1")
    ec1 = sp.Eq(a0 * n + a1 * sum_x, sum_y)
    ec2 = sp.Eq(a0 * sum_x + a1 * sum_x2, sum_xy)

    sol = sp.solve((ec1, ec2), (a0, a1))
    val_a0 = float(sol[a0])
    val_a1 = float(sol[a1])

    print(f"y = ({round(val_a1, decimales)})*x + ({round(val_a0, decimales)})")
    return [val_a0, val_a1]