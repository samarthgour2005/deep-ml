def calculate_eigenvalues(mat: list[list[float|int]])-> list[float]:
    a=mat[0][0]
    b=mat[0][1]
    c=mat[1][0]
    d=mat[1][1]
    trace=a+d
    det=(a*d) - (c*b)

    e1=(trace + (trace**2 - 4*det)**0.5)/2
    e2=(trace - (trace**2 - 4*det)**0.5)/2
    return [e1,e2]