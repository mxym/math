#!/usr/bin/env python3
"""Sanity checks for binary-gaussian-blackwell-window.md (NumPy/SciPy/mpmath).
Exact integer inequalities, then finite double-precision comparisons;
the latter do not certify suprema over an infinite tail or prove the limit.
"""
import math

import mpmath as mp
import numpy as np
from scipy.integrate import quad
from scipy.special import logsumexp, ndtri_exp

LOGSQRT2PI = 0.5 * math.log(2 * math.pi)


def g(u):
    x = abs(u) / 2
    if x < 0.05:
        return (1 / 24 - x*x / 240 + x**4 / 2268
                - x**6 / 21600)
    log_r = x + math.log(-math.expm1(-2 * x)) - math.log(2 * x)
    return (x / math.tanh(x) - 1 - log_r) / (4 * x*x)


def gap(nu):
    x = nu / 4
    if x < 0.05:
        return 1 / 12 - x*x / 360 + x**4 / 5670
    return (x + math.log(-math.expm1(-2 * x)) - math.log(2 * x)) / (2 * x*x)


def normalizer(sig):
    ns = np.arange(-40 * sig, 40 * sig + 1, dtype=float)
    return logsumexp(-0.5 * (ns / sig)**2)


def midpoint(a, sig, lz):
    a = np.asarray(a)
    y = a[..., None] + (np.arange(40 * sig, dtype=float) + 0.5) / sig
    lw = -0.5 * y*y
    log_sum = logsumexp(lw, axis=-1, keepdims=True)
    lq = log_sum[..., 0] - lz
    z = -ndtri_exp(lq)
    mu = np.sum(y * np.exp(lw - log_sum), axis=-1)
    deriv = mu * np.exp(lq + 0.5 * z*z + LOGSQRT2PI)
    return z, deriv


def mp_midpoint(a, sig, lz):
    # A far-tail log quantile can have an absolute double error which
    # dominates the h^2 term in the derivative. Recompute this test in MP.
    guess = float(midpoint(float(a), sig, float(lz))[0])
    x = mp.mpf(float(a))
    s = mp.mpf(sig)
    steps = math.ceil(sig * 300 / (math.sqrt(float(a)**2 + 300) + float(a))) + 1
    ys = [x + (mp.mpf(j) + mp.mpf(".5")) / s for j in range(steps)]
    ws = [mp.exp(-(y*y - ys[0]*ys[0])/2) for y in ys]
    total = mp.fsum(ws)
    lq = -ys[0]*ys[0]/2 + mp.log(total) - lz
    z = mp.mpf(guess)
    for _ in range(6):
        log_qz = mp.log(mp.erfc(z/mp.sqrt(2))/2)
        err = log_qz - lq
        z += err / mp.exp(-z*z/2 - log_qz - mp.log(2*mp.pi)/2)
    mu = mp.fsum(y*w for y,w in zip(ys,ws))/total
    return z, (mu * mp.exp(lq + z*z/2 + mp.log(2*mp.pi)/2) - 1)*s*s


def main():
    for k in range(1, 121):
        lhs = 3**(2*k+1) - 3
        rhs = 4 * (2*k+1) * (2*k) * (2*k-1)
        assert (lhs == rhs) if k <= 2 else (lhs > rhs)

    for nu in (0.005, 0.1, 0.5, 1.0, 4.0, 10.0, 50.0, 200.0):
        assert abs(gap(nu) - 4 * quad(g, 0, nu/2, epsabs=1e-12)[0] / nu) < 1e-10

    derivative_cases = 0
    centered_cases = 0
    window_cases = 0
    far_cases = 0
    for sig in (8, 16, 32, 64, 96):
        lz = normalizer(sig)
        a = np.array([0, .25, .5, 1, 2, math.sqrt(sig),
                      sig/10, sig/2, sig, 2*sig, 4*sig, 7*sig, 12*sig])
        with mp.workdps(60):
            # Poisson normalizer: the omitted terms are < exp(-2*pi^2*8^2).
            mlz = mp.log(sig * mp.sqrt(2*mp.pi))
            errs = np.abs([float(mp_midpoint(x, sig, mlz)[1]) - g(x/sig) for x in a])
        assert max(errs) < 0.0015, (sig, errs)
        derivative_cases += len(a)

        with mp.workdps(60):
            for nu in (16, 64, 256, 1024):
                m = nu * sig**2
                z1 = mp_midpoint((m/2 + .5)/sig, sig, mlz)[0]
                z2 = mp_midpoint((m/2 - .5)/sig, sig, mlz)[0]
                observed = float(sig**2 - (m/(z1+z2))**2)
                assert abs(observed - gap(nu)) * nu < 0.003, (sig, nu, observed)
                far_cases += 1

        for m in (1, 2, 9, sig, max(1, sig**2//8), sig**2//2,
                  sig**2, 2*sig**2, 4*sig**2):
            kk = np.array(sorted({m//2 + delta for delta in
                          (0, -1, 1, -4, 4, -sig, sig, -sig**2//3, sig**2//3)}))
            mid = np.stack([kk + .5, kk - m + .5], axis=1) / sig
            z, _ = midpoint(abs(mid), sig, lz)
            z *= np.sign(mid)
            observed = sig**2 - (m / (z[:, 0] - z[:, 1]))**2
            nu = m / sig**2
            assert max(observed) < gap(nu) + 0.003
            center = observed[np.searchsorted(kk, (m-1)//2)]
            assert abs(center - gap(nu)) < 0.002, (sig, m, center, gap(nu))
            assert max(observed) - center < 0.002
            window_cases += len(kk)
            centered_cases += 1

    print("PASS: inequalities, integrals, derivatives, centered gaps, sampled vertices, far windows =",
          120, 8, derivative_cases, centered_cases, window_cases, far_cases)


if __name__ == "__main__":
    main()
