import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    dot = sum( x * y for x,y in zip(a,b))
    sqrt_a = sum(x ** 2 for x in a) ** 0.5
    sqrt_b = sum(y ** 2 for y in b) ** 0.5

    if sqrt_a == 0 or sqrt_b == 0:
        return 0
    
    return dot / ( sqrt_a * sqrt_b )