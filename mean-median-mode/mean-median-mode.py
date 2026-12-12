from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    n = len(x)
    x.sort()

    mean = sum(x) / n
    mode , _ = Counter(x).most_common(1)[0]
    median = 0
    if n % 2 == 0:
        median = (x[n//2 - 1] + x[n//2]) / 2
    else:
        median = x[n//2]
    return {"mean": mean, "median": median, "mode": mode}