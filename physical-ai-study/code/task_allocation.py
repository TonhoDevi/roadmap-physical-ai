from itertools import permutations
import numpy as np

agents = ["amr_1", "amr_2", "arm_1", "worker_1"]
tasks  = ["move_pallet", "move_tote", "pick_part", "inspect"]
INF = 1e6                                   # "cannot do": large finite cost
# cost = estimated minutes (travel + execution); INF where capability is missing
C = np.array([[ 4,  3, INF, INF],
              [ 6,  2, INF, INF],
              [INF, INF, 1,  INF],
              [ 9,  5,  3,   4]])
# exhaustive search is fine for n = 4; use scipy.optimize.linear_sum_assignment
# (Hungarian-type, polynomial time) for realistic sizes
best = min(permutations(range(len(tasks))),
           key=lambda p: sum(C[i, p[i]] for i in range(len(agents))))
for i, j in enumerate(best):
    print(f"{agents[i]:9s} -> {tasks[j]}")
print("total cost:", int(sum(C[i, best[i]] for i in range(len(agents)))))  # 11
