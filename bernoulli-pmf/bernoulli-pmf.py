import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    pmf = [p if v == 1 else 1.0 - p for v in x]
    mean = p
    variance = p * (1.0 - p)
    return {
        "pmf": pmf,
        "mean": float(mean),
        "variance": float(variance),
    }