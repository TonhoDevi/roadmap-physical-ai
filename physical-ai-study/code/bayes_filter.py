import numpy as np

# States: 0 = occupied, 1 = free. P[s, s'] = P(s' | s).
P = np.array([[0.9, 0.1],
              [0.2, 0.8]])
Z_motion = np.array([0.8, 0.1])   # Z(o = motion | s)

def belief_update(b, likelihood, P=P):
    prior = P.T @ b               # prediction: sum_s P(s'|s) b(s)
    post = likelihood * prior     # correction (unnormalized)
    return post / post.sum()      # normalization (eta)

b = np.array([0.5, 0.5])
for _ in range(2):
    b = belief_update(b, Z_motion)
    print(round(b[0], 4))         # 0.9072, then 0.9873
