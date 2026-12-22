import numpy as np
def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:

    mat = np.asarray(matrix, dtype=float)

    if mode == "row":
        return np.mean(mat, axis=1).tolist()
    elif mode == "column":
        return np.mean(mat, axis=0).tolist()
    else:
        raise ValueError("Mode must be 'row' or 'column'")


    