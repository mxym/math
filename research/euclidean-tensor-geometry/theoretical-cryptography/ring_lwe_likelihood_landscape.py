"""Finite screen of coordinate ascent on a Ring-LWE periodic-error score.

This is a heuristic experiment, not a solver or a complexity claim. The error
law is an exactly sampled, truncated coefficientwise discrete Gaussian.
"""

from __future__ import annotations

import argparse
import json
from time import perf_counter

import numpy as np


def discrete_gaussian(rng: np.random.Generator, sigma: float, shape: tuple[int, ...]) -> np.ndarray:
    limit = max(8, int(np.ceil(8 * sigma)))
    values = np.arange(-limit, limit + 1, dtype=np.int64)
    weights = np.exp(-(values.astype(float) ** 2) / (2 * sigma**2))
    weights /= weights.sum()
    return rng.choice(values, size=shape, p=weights)


def negacyclic_shifts(a: np.ndarray) -> np.ndarray:
    """shifts[j,i,:] is X**j * a_i in Z[X]/(X**N+1)."""
    n = a.shape[1]
    shifts = np.empty((n, *a.shape), dtype=np.int64)
    for j in range(n):
        shifts[j] = np.roll(a, j, axis=1)
        if j:
            shifts[j, :, :j] *= -1
    return shifts


def reference_product(a: np.ndarray, s: np.ndarray) -> np.ndarray:
    """Independent scalar-loop check of one negacyclic product."""
    n = len(s)
    out = np.zeros(n, dtype=np.int64)
    for j in range(n):
        for k in range(n):
            pos = j + k
            out[pos % n] += (1 if pos < n else -1) * int(a[j]) * int(s[k])
    return out


def score(residual: np.ndarray, cos_table: np.ndarray, q: int) -> float:
    return float(cos_table[residual % q].sum())


def ascend(
    start: np.ndarray,
    b: np.ndarray,
    shifts: np.ndarray,
    cos_table: np.ndarray,
    q: int,
    sweeps: int,
) -> tuple[np.ndarray, float, int]:
    guess = start.copy()
    residual = (b - np.tensordot(guess, shifts, axes=(0, 0))) % q
    current = score(residual, cos_table, q)
    deltas = np.arange(q, dtype=np.int64)[:, None, None]
    completed = 0
    for _ in range(sweeps * len(guess)):
        best_value = current
        best_j = -1
        best_delta = 0
        for j in range(len(guess)):
            proposed = (residual[None, :, :] - deltas * shifts[j][None, :, :]) % q
            values = cos_table[proposed].sum(axis=(1, 2))
            best = int(np.argmax(values))
            if best and values[best] > best_value + 1e-9:
                best_value = float(values[best])
                best_j = j
                best_delta = best
        if best_j < 0:
            break
        guess[best_j] = (guess[best_j] + best_delta) % q
        residual = (residual - best_delta * shifts[best_j]) % q
        current = best_value
        completed += 1
    return guess, current, completed


def trial(n: int, q: int, m: int, sigma: float, seed: int, restarts: int, sweeps: int) -> dict:
    rng = np.random.default_rng(seed)
    a = rng.integers(0, q, size=(m, n), dtype=np.int64)
    secret = rng.integers(0, q, size=n, dtype=np.int64)
    shifts = negacyclic_shifts(a)
    error = discrete_gaussian(rng, sigma, (m, n))
    b = (np.tensordot(secret, shifts, axes=(0, 0)) + error) % q
    for i in range(min(m, 3)):
        assert np.array_equal((reference_product(a[i], secret) + error[i]) % q, b[i])
    cos_table = np.cos(2 * np.pi * np.arange(q) / q)
    true_score = score(error, cos_table, q)
    starts = []
    for _ in range(restarts):
        starts.append(("random", rng.integers(0, q, size=n, dtype=np.int64)))
    for k in sorted({1, 2, max(2, n // 2)}):
        guess = secret.copy()
        positions = rng.choice(n, size=k, replace=False)
        offsets = rng.integers(1, q, size=k, dtype=np.int64)
        guess[positions] = (guess[positions] + offsets) % q
        starts.append((f"{k}_wrong", guess))
    results = []
    for label, start in starts:
        found, value, used = ascend(start, b, shifts, cos_table, q, sweeps)
        results.append({
            "start": label,
            "success": bool(np.array_equal(found, secret)),
            "correct_coordinates": int(np.count_nonzero(found == secret)),
            "score": round(value, 4),
            "updates": used,
        })
    return {"N": n, "q": q, "m": m, "sigma": sigma, "seed": seed,
            "true_score": round(true_score, 4), "results": results}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n", type=int, default=8)
    parser.add_argument("--q", type=int, default=97)
    parser.add_argument("--m", type=int, default=128)
    parser.add_argument("--sigma", type=float, default=2.0)
    parser.add_argument("--seed", type=int, default=17)
    parser.add_argument("--restarts", type=int, default=4)
    parser.add_argument("--sweeps", type=int, default=6)
    args = parser.parse_args()
    assert args.n > 0 and args.n & (args.n - 1) == 0
    assert args.q > 2 and args.m > 0 and args.sigma > 0
    start = perf_counter()
    result = trial(args.n, args.q, args.m, args.sigma, args.seed, args.restarts, args.sweeps)
    result["elapsed_seconds"] = round(perf_counter() - start, 3)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
