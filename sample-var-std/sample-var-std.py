import numpy as np

def sample_var_std(x: list) -> dict:
    n = len(x)
    mean = sum(x) / n
    s_squares = []
    for i in x:
        s_squares.append((i - mean) ** 2)
    variance = sum(s_squares) / (n - 1)
    
    return {"variance": variance, "standard_deviation": variance ** 0.5}