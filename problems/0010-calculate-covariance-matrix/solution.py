import numpy as np

def calculate_covariance_matrix(vectors: list[list[float]]) -> list[list[float]]:
    data = np.asarray(vectors, dtype=float)
    cov_matrix = np.cov(data)
    return np.atleast_2d(cov_matrix).tolist()