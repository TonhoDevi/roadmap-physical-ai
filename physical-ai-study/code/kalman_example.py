import numpy as np

F = np.array([[1., 1.], [0., 1.]]); H = np.array([[1., 0.]])
Q = 0.01 * np.eye(2); R = np.array([[0.25]])
x = np.array([0., 1.]); P = np.eye(2)

def kf_step(x, P, z):
    x, P = F @ x, F @ P @ F.T + Q                 # predict (Eq. 3.4)
    S = H @ P @ H.T + R                           # innovation covariance
    K = P @ H.T @ np.linalg.inv(S)                # Kalman gain
    x = x + K @ (z - H @ x)                       # update (Eq. 3.5)
    P = (np.eye(2) - K @ H) @ P
    return x, P

x, P = kf_step(x, P, np.array([1.3]))
print(np.round(x, 4), round(P[0, 0], 4))         # [1.2668 1.1327] 0.2223
