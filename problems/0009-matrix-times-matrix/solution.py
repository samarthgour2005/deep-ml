import numpy as np

def matrixmul(a: list[list[int|float]], b: list[list[int|float]]) -> list[list[int|float]]:
    try:
        a_np = np.asarray(a, dtype=float)
        b_np = np.asarray(b, dtype=float)
        c = a_np @ b_np
        return c.tolist()
    except ValueError:
        return -1