#!/usr/bin/env python3
"""Check whether a low-degree binary quotient lift enforces integrality."""

from itertools import combinations

import cvxpy as cp


def masks(n, degree):
    return [sum(1 << i for i in c)
            for r in range(min(n, degree) + 1)
            for c in combinations(range(n), r)]


def solve(target, order):
    basis = masks(3, order)
    moments = masks(3, 2 * order)
    idx = {z: i for i, z in enumerate(moments)}
    y = cp.Variable(len(moments))
    constraints = [y[idx[0]] == 1,
                   y[[[idx[u | v] for v in basis] for u in basis]] >> 0]
    coeffs = (1.0, 2.0, 4.0)
    objective = target * target
    for i in range(3):
        objective += (-2 * target * coeffs[i] + coeffs[i] ** 2) * y[idx[1 << i]]
        for j in range(i + 1, 3):
            objective += 2 * coeffs[i] * coeffs[j] * y[idx[(1 << i) | (1 << j)]]
    prob = cp.Problem(cp.Minimize(objective), constraints)
    prob.solve(solver=cp.SCS, eps=1e-8, max_iters=50000)
    return prob.status, prob.value


for target in (0.5, 1.5, 3.5):
    exact = min((target - value) ** 2 for value in range(8))
    print({"target": target, "exact": exact,
           "degree2": solve(target, 1), "degree4": solve(target, 2),
           "degree6": solve(target, 3)})

