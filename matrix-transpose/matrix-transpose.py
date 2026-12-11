import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    rows = len(A)
    cols = len(A[0])

    result = []

    for i in range(cols):
        row = []
        for j in range(rows):
            row.append(A[j][i])
        result.append(row)
    
    return np.array(result)