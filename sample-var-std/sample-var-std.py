import numpy as np

def sample_var_std(x: list) -> dict:
    n = len(x)
    mean = sum(x) / n
    variance = sum((i - mean) ** 2 for i in x) / (n - 1)
    return {"variance": variance, "standard_deviation": variance ** 0.5}