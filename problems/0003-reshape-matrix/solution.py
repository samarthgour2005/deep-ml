import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    a_np = np.asarray(a)

    if a_np.size != new_shape[0] * new_shape[1]:
        return []

    reshaped_matrix = a_np.reshape(new_shape)
    return reshaped_matrix.tolist()
    