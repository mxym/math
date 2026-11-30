#!/usr/bin/env python3
"""Cyclotomic-unit orbit screen on a rank-three Ring-SIS kernel basis.

This tests unit rescaling of *already found basis rows*. It is not an SVP
algorithm for arbitrary module vectors and does not claim Ring-LWE recovery.
"""

import argparse
import json
from math import exp, log, pi
from random import Random
from time import perf_counter

import numpy as np
from fpylll import BKZ, IntegerMatrix, LLL

from rank3_sis_lll_probe import kernel_basis, mul


def odd_spectrum(v, twiddle):
    """v evaluated at exp(pi*i*(2h+1)/N), h=0,...,N-1."""
    return len(v) * np.fft.ifft(np.asarray(v, dtype=float) * twiddle)


def unit_coeffs(j, n, inverse=False):
    coeffs = [0] * n
    exponents = (j * k for k in range(pow(j, -1, 2 * n))) if inverse else range(j)
    for exponent in exponents:
        position = exponent % (2 * n)
        coeffs[position % n] += -1 if position >= n else 1
    return coeffs


def negacyclic_mul(a, b):
    n = len(a)
    result = [0] * n
    for i, ai in enumerate(a):
        if not ai:
            continue
        for j, bj in enumerate(b):
            if bj:
                position = i + j
                result[position % n] += (-1 if position >= n else 1) * ai * bj
    return result


def unit_factors(n, twiddle):
    factors = []
    moves = []
    for j in range(3, n, 2):
        unit = unit_coeffs(j, n)
        inverse = unit_coeffs(j, n, inverse=True)
        assert negacyclic_mul(unit, inverse) == [1] + [0] * (n - 1)
        factor = np.abs(odd_spectrum(unit, twiddle)) ** 2
        assert np.all(factor > 0)
        factors.extend((factor, 1 / factor))
        moves.extend(((j, 1), (j, -1)))
    return np.asarray(factors), moves


def scores_for_row(row, n, twiddle, factors, moves, max_moves):
    pieces = [row[i * n:(i + 1) * n] for i in range(3)]
    energy = sum(np.abs(odd_spectrum(piece, twiddle)) ** 2 for piece in pieces)
    q = sum(int(x) ** 2 for x in row)
    assert abs(float(np.mean(energy)) / q - 1) < 1e-7
    continuous_lb = float(exp(np.mean(np.log(energy))))
    weighted = energy.copy()
    selected = []
    for _ in range(max_moves):
        candidates = np.mean(factors * weighted[None, :], axis=1)
        best_index = int(np.argmin(candidates))
        if candidates[best_index] >= np.mean(weighted) * (1 - 1e-10):
            break
        weighted *= factors[best_index]
        selected.append(moves[best_index])
    return q, continuous_lb, float(np.mean(weighted)), selected


def verify_relation(row, a1, a2, q):
    n = len(a1)
    x, y, z = (row[i * n:(i + 1) * n] for i in range(3))
    ax, ay = mul(x, a1, q), mul(y, a2, q)
    assert all((ax[i] + ay[i] + z[i]) % q == 0 for i in range(n))
    assert any(int(c) % q for c in row)


def exact_unit_apply(row, selected, n):
    pieces = [row[i * n:(i + 1) * n] for i in range(3)]
    for j, sign in selected:
        unit = unit_coeffs(j, n, inverse=sign < 0)
        pieces = [negacyclic_mul(piece, unit) for piece in pieces]
    return [x for piece in pieces for x in piece]


def centered_mod_q(row, q):
    row = np.asarray(row, dtype=np.int64)
    return (row + q // 2) % q - q // 2


def unit_multiply_centered(row, unit, q, n):
    pieces = []
    for start in range(0, 3 * n, n):
        convolution = np.convolve(row[start:start+n], unit)
        folded = convolution[:n].copy()
        folded[:n-1] -= convolution[n:]
        pieces.append(centered_mod_q(folded, q))
    return np.concatenate(pieces)


def modular_unit_screen(basis, a1, a2, q, n):
    """One unit move followed by mod-q centering, over every basis row."""
    units = [(j, sign, np.asarray(unit_coeffs(j, n, sign < 0),
                                  dtype=np.int64))
             for j in range(3, n, 2) for sign in (1, -1)]
    baseline = None
    improved = None
    started = perf_counter()
    for i in range(3 * n):
        raw = [int(basis[i, j]) for j in range(3 * n)]
        if not any(c % q for c in raw):
            continue
        centered = centered_mod_q(raw, q)
        q_centered = int(np.dot(centered, centered))
        if baseline is None or q_centered < baseline:
            baseline = q_centered
        if improved is None or q_centered < improved[0]:
            improved = (q_centered, centered.copy(), None)
        for j, sign, unit in units:
            candidate = unit_multiply_centered(centered, unit, q, n)
            q_candidate = int(np.dot(candidate, candidate))
            if q_candidate < improved[0]:
                improved = (q_candidate, candidate, [j, sign])
    assert improved is not None
    verify_relation([int(x) for x in improved[1]], a1, a2, q)
    return {"best_centered_basis_Q": baseline,
            "best_one_unit_then_center_Q": improved[0],
            "best_unit_move": improved[2],
            "gain_over_centered_basis_Q": round(baseline / improved[0], 5),
            "seconds": round(perf_counter() - started, 3)}


def screen(basis, a1, a2, q, n, twiddle, factors, moves, max_moves):
    rows = [[int(basis[i, j]) for j in range(3 * n)]
            for i in range(3 * n)]
    rows = [row for row in rows if any(c % q for c in row)]
    assert rows
    base = None
    improved = None
    lower = None
    for row in rows:
        q_row, q_lower, q_greedy, selected = scores_for_row(
            row, n, twiddle, factors, moves, max_moves)
        if base is None or q_row < base[0]:
            base = (q_row, row)
        if lower is None or q_lower < lower:
            lower = q_lower
        if improved is None or q_greedy < improved[0]:
            improved = (q_greedy, row, selected)
    exact = exact_unit_apply(improved[1], improved[2], n)
    verify_relation(exact, a1, a2, q)
    q_exact = sum(x * x for x in exact)
    assert abs(q_exact / improved[0] - 1) < 1e-7
    return {
        "nontrivial_basis_rows": len(rows),
        "best_basis_Q": base[0],
        "best_unit_greedy_Q": q_exact,
        "unit_moves": improved[2],
        "unit_gain_Q": round(base[0] / q_exact, 5),
        "continuous_orbit_Q_lower": round(lower, 5),
        "max_possible_basis_row_unit_gain_Q": round(base[0] / lower, 5),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--N", type=int, choices=(64, 128), required=True)
    parser.add_argument("--q", type=int, required=True)
    parser.add_argument("--sigma", type=float, required=True)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--bkz-block", type=int, default=20)
    parser.add_argument("--bkz-loops", type=int, default=2)
    parser.add_argument("--precision", type=int, default=0)
    parser.add_argument("--max-unit-moves", type=int, default=16)
    parser.add_argument("--modular-neighbors", action="store_true")
    args = parser.parse_args()
    n, q = args.N, args.q
    assert (q - 1) % (2 * n) == 0
    rng = Random(args.seed)
    a1 = [rng.randrange(q) for _ in range(n)]
    a2 = [rng.randrange(q) for _ in range(n)]
    basis_rows = kernel_basis(a1, a2, q)
    basis_rows = basis_rows[2 * n:] + basis_rows[:2 * n]  # q-first baseline
    basis = IntegerMatrix.from_matrix(basis_rows)
    twiddle = np.exp(1j * pi * np.arange(n) / n)
    factors, moves = unit_factors(n, twiddle)
    # A deliberately unbalanced vector verifies that the unit search can move.
    synthetic = unit_coeffs(3, n) + [0] * (2 * n)
    _, _, synthetic_q, synthetic_moves = scores_for_row(
        synthetic, n, twiddle, factors, moves, args.max_unit_moves)
    assert synthetic_moves and abs(synthetic_q - 1) < 1e-7
    budget = q * q * log(n) / (2 * pi * pi * args.sigma * args.sigma)
    started = perf_counter()
    LLL.reduction(basis, delta=0.99)
    lll_time = perf_counter() - started
    lll = screen(basis, a1, a2, q, n, twiddle, factors, moves,
                 args.max_unit_moves)
    if args.modular_neighbors:
        lll["modular_unit_neighbors"] = modular_unit_screen(
            basis, a1, a2, q, n)
    bkz = None
    if args.bkz_block:
        started = perf_counter()
        BKZ.reduction(basis,
                      BKZ.Param(block_size=args.bkz_block,
                                max_loops=args.bkz_loops,
                                flags=BKZ.MAX_LOOPS),
                      float_type="mpfr" if args.precision else None,
                      precision=args.precision)
        bkz_time = perf_counter() - started
        bkz = screen(basis, a1, a2, q, n, twiddle, factors, moves,
                     args.max_unit_moves)
        if args.modular_neighbors:
            bkz["modular_unit_neighbors"] = modular_unit_screen(
                basis, a1, a2, q, n)
        bkz["seconds"] = round(bkz_time, 3)
    print(json.dumps({"N": n, "q": q, "sigma": args.sigma,
                      "seed": args.seed, "Fourier_Q_budget": round(budget, 5),
                      "LLL": {**lll, "seconds": round(lll_time, 3)},
                      "BKZ": bkz}, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
