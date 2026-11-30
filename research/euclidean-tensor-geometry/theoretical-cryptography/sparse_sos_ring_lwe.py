#!/usr/bin/env python3
"""Sparse Boolean moment relaxations for small, explicitly scoped Ring-LWE toys.

Secret coefficients are restricted to {-1,+1}; quotient coefficients use a
three-bit range [-4,3].  This is *not* a test of uniform-secret Ring-LWE.
The objective is the Gaussian negative log likelihood up to a scalar.
"""

import argparse
from itertools import combinations, product
from math import ceil, exp
from random import Random
import time

import cvxpy as cp
import numpy as np


def convolution_matrix(a):
    n = len(a)
    M = np.zeros((n, n), dtype=int)
    for i in range(n):
        for j in range(n):
            k = i + j
            M[k % n, j] += (-1 if k >= n else 1) * a[i]
    return M


def centered(x, q):
    return (x + q // 2) % q - q // 2


def make_instance(n, q, m, sigma, seed, error_law="rounded"):
    rng = Random(seed)
    if error_law not in ("rounded", "discrete"):
        raise ValueError("error_law must be rounded or discrete")
    if error_law == "discrete":
        tail = ceil(12 * sigma)
        support = list(range(-tail, tail + 1))
        weights = [exp(-(x * x) / (2 * sigma * sigma)) for x in support]
    secret = np.array([rng.choice((-1, 1)) for _ in range(n)], dtype=int)
    rows = []
    for _ in range(m):
        a = np.array([rng.randrange(q) - q // 2 for _ in range(n)], dtype=int)
        A = convolution_matrix(a)
        if error_law == "discrete":
            e = np.array(rng.choices(support, weights=weights, k=n), dtype=int)
        else:
            e = np.array([round(rng.gauss(0, sigma)) for _ in range(n)],
                         dtype=int)
        b = centered(A @ secret + e, q)
        k_true = (b - A @ secret - e) // q
        assert np.array_equal(b - A @ secret - q * k_true, e)
        rows.append((A, b, e, k_true))
    return secret, rows


def masks(n, degree):
    return [sum(1 << i for i in c)
            for r in range(degree + 1)
            for c in combinations(range(n), r)]


def exact_optimum(n, q, rows, k_min=-4, k_max=3):
    best, winners = float("inf"), []
    for bits in product((0, 1), repeat=n):
        s = 2 * np.asarray(bits, dtype=int) - 1
        total = 0
        for A, b, _, _ in rows:
            residual = b - A @ s
            candidates = [residual - q * k
                          for k in range(k_min, k_max + 1)]
            total += int(np.sum(np.min(np.square(candidates), axis=0)))
        if total < best:
            best, winners = total, [tuple(s)]
        elif total == best:
            winners.append(tuple(s))
    return best, winners


def run_sos(n, q, rows, degree, max_iters, eps, group_size,
            force_uniform_secret=False, quotient_encoding="binary"):
    if n % group_size:
        raise ValueError("group_size must divide N")
    order = degree // 2
    bits_per_quotient = 3 if quotient_encoding == "binary" else 8
    local_vars = n + bits_per_quotient * group_size
    basis = masks(local_vars, order)
    moments = masks(local_vars, 2 * order)
    index = {mask: i for i, mask in enumerate(moments)}
    matrix_indices = np.array([[index[u | v] for v in basis] for u in basis], dtype=int)
    secret_masks = masks(n, min(n, 2 * order))
    common = cp.Variable(len(secret_masks))
    common_index = {mask: i for i, mask in enumerate(secret_masks)}
    constraints = [common[common_index[0]] == 1]
    if force_uniform_secret:
        constraints.append(common == np.array(
            [0.5 ** z.bit_count() for z in secret_masks], dtype=float))
    objective = 0
    objective_constant = 0.0
    local_moments = []
    for A, b, _, _ in rows:
        for start in range(0, n, group_size):
            y = cp.Variable(len(moments))
            local_moments.append(y)
            constraints.append(y[[index[z] for z in secret_masks]] == common)
            constraints.append(y[matrix_indices] >> 0)
            if quotient_encoding == "onehot":
                for offset in range(group_size):
                    bits = [n + 8 * offset + v for v in range(8)]
                    constraints.append(cp.sum(y[[index[1 << bit] for bit in bits]]) == 1)
                    constraints.append(y[[index[(1 << bits[v]) | (1 << bits[w])]
                                          for v in range(8)
                                          for w in range(v + 1, 8)]] == 0)
            objective_coeff = np.zeros(len(moments), dtype=float)

            for offset in range(group_size):
                ell = start + offset
                # Scale e=b-A(2x-1)-q*k by q before SDP canonicalization.
                # Binary k=-4+t0+2t1+4t2; one-hot k=sum_v(v-4)y_v.
                # Scale each residual by q before SDP canonicalization.
                constant = float(b[ell] + np.sum(A[ell, :])
                                 + (4 * q if quotient_encoding == "binary" else 0)) / q
                coeffs = [float(-2 * z) / q for z in A[ell, :]] + [0.0] * (
                    bits_per_quotient * group_size)
                if quotient_encoding == "binary":
                    for bit, weight in enumerate((1.0, 2.0, 4.0)):
                        coeffs[n + 3 * offset + bit] = -weight
                else:
                    for v in range(8):
                        coeffs[n + 8 * offset + v] = float(4 - v)
                objective_constant += constant * constant
                for i, ci in enumerate(coeffs):
                    if ci:
                        objective_coeff[index[1 << i]] += 2 * constant * ci + ci * ci
                for i in range(local_vars):
                    if not coeffs[i]:
                        continue
                    for j in range(i + 1, local_vars):
                        if coeffs[j]:
                            objective_coeff[index[(1 << i) | (1 << j)]] += (
                                2 * coeffs[i] * coeffs[j])
            objective += objective_coeff @ y

    problem = cp.Problem(cp.Minimize(objective + objective_constant), constraints)
    start = time.time()
    problem.solve(solver=cp.SCS, eps=eps, max_iters=max_iters,
                  verbose=False, warm_start=False)
    elapsed = time.time() - start
    result = {"status": problem.status,
              "bound": None if problem.value is None else float(problem.value) * q * q,
              "seconds": elapsed,
              "quotient_encoding": quotient_encoding,
              "group_size": group_size, "clique_count": len(local_moments),
              "basis_size": len(basis), "moment_count_per_clique": len(moments)}
    info = (problem.solver_stats.extra_stats or {}).get("info", {})
    result["solver_residuals"] = {
        k: info.get(k) for k in ("res_pri", "res_dual", "gap")
    }
    if common.value is not None:
        moments_secret = {z: float(common.value[common_index[z]]) for z in secret_masks}
        estimated = [2 * moments_secret[1 << i] - 1 for i in range(n)]
        result["secret_first_moments"] = [round(x, 5) for x in estimated]
        if order == 2:
            sbasis = masks(n, 2)
            M = np.array([[moments_secret[u | v] for v in sbasis] for u in sbasis])
            eigs = np.linalg.eigvalsh((M + M.T) / 2)
            result["secret_moment_rank_1e-3"] = int(np.sum(eigs > 1e-3))
            result["secret_moment_eigs_top"] = [round(float(x), 5) for x in eigs[-4:]]
    return result


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--n", type=int, default=4)
    p.add_argument("--q", type=int, default=17)
    p.add_argument("--m", type=int, default=2)
    p.add_argument("--sigma", type=float, default=1.5)
    p.add_argument("--seed", type=int, default=20261130)
    p.add_argument("--degree", type=int, choices=(2, 4), default=2)
    p.add_argument("--max-iters", type=int, default=10000)
    p.add_argument("--eps", type=float, default=1e-7)
    p.add_argument("--group-size", type=int, default=1)
    p.add_argument("--force-uniform-secret", action="store_true")
    p.add_argument("--quotient-encoding", choices=("binary", "onehot"),
                   default="binary")
    args = p.parse_args()
    s, rows = make_instance(args.n, args.q, args.m, args.sigma, args.seed)
    if not all(np.all((-4 <= k) & (k <= 3)) for _, _, _, k in rows):
        raise ValueError("true quotient outside the declared [-4,3] range")
    exact, winners = exact_optimum(args.n, args.q, rows)
    result = run_sos(args.n, args.q, rows, args.degree, args.max_iters,
                     args.eps, args.group_size, args.force_uniform_secret,
                     args.quotient_encoding)
    print({"N": args.n, "q": args.q, "m": args.m, "sigma": args.sigma,
           "seed": args.seed, "degree": args.degree,
           "force_uniform_secret": args.force_uniform_secret,
           "true_secret": s.tolist(),
           "true_error_norm2": int(sum(np.sum(e * e) for _, _, e, _ in rows)),
           "exact_ml": exact, "winner_count": len(winners),
           "true_is_ml": tuple(s) in winners, "sos": result})


if __name__ == "__main__":
    main()

