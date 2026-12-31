import numpy as np
def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    if not a or not b or len(a[0])!=len(b[0]):
        return -1
    a_matrix = np.array(a)
    b_matrix = np.array(b)
    return (a_matrix @ b_matrix).tolist()