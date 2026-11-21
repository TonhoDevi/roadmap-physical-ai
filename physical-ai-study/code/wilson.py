from math import sqrt

def wilson(k, n, z=1.96):
    p = k / n
    denom = 1 + z**2 / n
    center = (p + z**2 / (2 * n)) / denom
    half = z / denom * sqrt(p * (1 - p) / n + z**2 / (4 * n**2))
    return center - half, center + half

print([round(v, 3) for v in wilson(17, 20)])   # [0.64, 0.948]
print([round(v, 3) for v in wilson(19, 20)])   # [0.764, 0.991]
print([round(v, 3) for v in wilson(10, 10)])   # used in Ch. 11 pitfalls
