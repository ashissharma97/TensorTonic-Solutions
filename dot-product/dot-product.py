import numpy as np

def dot_product(x: list, y: list) -> float:
    np_x = np.array(x, dtype=float)
    np_y = np.array(y, dtype=float)
    return np.dot(np_x,np_y)