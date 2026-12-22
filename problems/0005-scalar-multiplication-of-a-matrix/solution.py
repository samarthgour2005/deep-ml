import numpy as np
def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    mat=np.asarray(matrix,dtype=float)

    return (mat*scalar).tolist()