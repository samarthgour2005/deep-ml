import numpy as np

def transform_matrix(A: list[list[int|float]], T: list[list[int|float]], S: list[list[int|float]]) -> list[list[int|float]]:
    a=np.asarray(A,dtype=float)
    t=np.asarray(T,dtype=float)
    s=np.asarray(S,dtype=float)

    if (np.linalg.det(t)==0 ) or(np.linalg.det(s)==0 ):
        return -1
    tt= np.linalg.inv(t)
    return (tt @ a @ s ).tolist()