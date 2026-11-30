#!/usr/bin/env python3
"""Degree-two or degree-four Ring-LWE toy SOS with exact quotient categories.

Each quotient category has its own pseudo-moment sequence over the shared
Boolean secret. The category sequences sum to one common secret sequence
across all equations. This remains a local relaxation, not full SOS.
"""

import argparse
import math
import time

import cvxpy as cp
import numpy as np

from sparse_sos_ring_lwe import exact_optimum, make_instance, masks


def solve(n, q, rows, force_uniform_secret, eps, max_iters, solver, degree,
          quotient_radius):
    basis = masks(n, degree // 2)
    moments = masks(n, degree)
    index = {z: i for i, z in enumerate(moments)}
    matrix_indices = np.array([[index[u | v] for v in basis] for u in basis])
    common = cp.Variable(len(moments))
    constraints = [common[index[0]] == 1]
    if force_uniform_secret:
        constraints.append(common == np.array(
            [0.5 ** z.bit_count() for z in moments], dtype=float))
    objective = 0
    for A, b, _, _ in rows:
        for ell in range(n):
            categories = []
            for k in range(-quotient_radius, quotient_radius + 1):
                y = cp.Variable(len(moments))
                categories.append(y)
                constraints.append(y[matrix_indices] >> 0)
                constant = float(b[ell] + np.sum(A[ell, :]) - q * k) / q
                coeffs = np.array([-2 * float(z) / q for z in A[ell, :]])
                objective_coeff = np.zeros(len(moments), dtype=float)
                objective_coeff[index[0]] = constant * constant
                for i, ci in enumerate(coeffs):
                    objective_coeff[index[1 << i]] += 2 * constant * ci + ci * ci
                    for j in range(i + 1, n):
                        objective_coeff[index[(1 << i) | (1 << j)]] += (
                            2 * ci * coeffs[j])
                objective += objective_coeff @ y
            constraints.append(sum(categories) == common)
    problem = cp.Problem(cp.Minimize(objective), constraints)
    start = time.time()
    if solver == "SCS":
        problem.solve(solver=cp.SCS, eps=eps, max_iters=max_iters,
                      verbose=False, warm_start=False)
    else:
        problem.solve(solver=cp.CLARABEL, tol_gap_abs=eps,
                      tol_feas=eps, max_iter=max_iters,
                      verbose=False, warm_start=False)
    elapsed = time.time() - start
    result = {"status": problem.status,
              "bound": None if problem.value is None else float(problem.value) * q * q,
              "seconds": elapsed, "secret_basis_size": len(basis),
              "category_count": (2 * quotient_radius + 1) * n * len(rows),
              "secret_moment_count": len(moments)}
    info = (problem.solver_stats.extra_stats or {}).get("info", {})
    result["solver_residuals"] = {
        k: info.get(k) for k in ("res_pri", "res_dual", "gap")}
    if common.value is not None:
        vals = np.asarray(common.value)
        result["secret_first_moments"] = [
            round(2 * float(vals[index[1 << i]]) - 1, 5) for i in range(n)]
        M = np.array([[vals[index[u | v]] for v in basis] for u in basis])
        eigs = np.linalg.eigvalsh((M + M.T) / 2)
        result["secret_moment_rank_1e-3"] = int(np.sum(eigs > 1e-3))
    return result


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--n", type=int, default=8)
    p.add_argument("--q", type=int, default=31)
    p.add_argument("--m", type=int, default=2)
    p.add_argument("--sigma", type=float, default=1.5)
    p.add_argument("--error-law", choices=("discrete", "rounded"),
                   default="discrete")
    p.add_argument("--seed", type=int, default=20261130)
    p.add_argument("--force-uniform-secret", action="store_true")
    p.add_argument("--eps", type=float, default=1e-6)
    p.add_argument("--max-iters", type=int, default=10000)
    p.add_argument("--solver", choices=("SCS", "CLARABEL"), default="SCS")
    p.add_argument("--degree", type=int, choices=(2, 4), default=4)
    p.add_argument("--quotient-radius", type=int, default=0,
                   help="0 chooses a symmetric range covering every +/-1 candidate")
    args = p.parse_args()
    secret, rows = make_instance(args.n, args.q, args.m, args.sigma,
                                 args.seed, args.error_law)
    radius = args.quotient_radius
    if radius == 0:
        max_residual = max(float(np.max(np.abs(b) + np.sum(np.abs(A), axis=1)))
                           for A, b, _, _ in rows)
        radius = math.ceil(max_residual / args.q + 0.5)
    if radius < 1:
        raise ValueError("quotient radius must be positive")
    if not all(np.all((-radius <= k) & (k <= radius))
               for _, _, _, k in rows):
        raise ValueError("true quotient outside declared range")
    exact, winners = exact_optimum(args.n, args.q, rows, -radius, radius)
    result = solve(args.n, args.q, rows, args.force_uniform_secret,
                   args.eps, args.max_iters, args.solver, args.degree, radius)
    rounded_secret = [1 if z >= 0 else -1
                      for z in result.get("secret_first_moments", [])]
    print({"N": args.n, "q": args.q, "m": args.m, "sigma": args.sigma,
           "error_law": args.error_law,
           "seed": args.seed, "true_secret": secret.tolist(),
           "true_is_ml": tuple(secret) in winners, "exact_ml": exact,
           "rounded_secret": rounded_secret,
           "rounded_secret_is_true": rounded_secret == secret.tolist(),
           "force_uniform_secret": args.force_uniform_secret,
           "degree": args.degree,
           "quotient_radius": radius,
           "sos": result})


if __name__ == "__main__":
    main()

