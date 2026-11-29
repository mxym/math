#!/usr/bin/env python3
"""Finite consistency checks for cq-all-active-quotient-window.md; NumPy only."""
from itertools import product
from math import log, sqrt

import numpy as np

BITS = tuple(product((0, 1), repeat=3))
ID = np.eye(2, dtype=complex)
SX = np.array([[0, 1], [1, 0]], dtype=complex)
SY = np.array([[0, -1j], [1j, 0]], dtype=complex)
SZ = np.diag([1., -1.]).astype(complex)
FACE = (1, 3, 5, 7)  # retained X, XY, XZ, XYZ
EPS = 1e-11


def functional(a, f):
    vals, vecs = np.linalg.eigh(a)
    return (vecs * f(vals)) @ vecs.conj().T


def log_vector(vals):
    out = np.zeros_like(vals)
    out[vals > EPS] = np.log(vals[vals > EPS])
    return out


def logm(a):
    return functional(a, log_vector)


def root(a):
    return functional(a, lambda vals: np.sqrt(np.maximum(vals, 0)))


def support(a):
    return functional(a, lambda vals: (vals > EPS).astype(float))


def unitary(a, t):
    return functional(a, lambda vals: np.exp(1j*t*vals))


def norm(a):
    return float(np.linalg.norm(a))


def projlabel(mask, xyz):
    return tuple(xyz[j] for j in range(3) if mask & (1 << j))


def entropy(v):
    p = (1+v)/2
    return -p*log(p)-(1-p)*log(1-p)


def get_parameter(a):
    lo, hi = 0., a
    for _ in range(70):
        mid = (lo+hi)/2
        if log(2)+entropy(sqrt(a*a+mid*mid)) > 2*entropy(a):
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def make_source(singular=False):
    a = .5
    b = get_parameter(a)
    out = {}
    for x, y, z in BITS:
        left = (ID+a*(-1)**x*SZ+b*(-1)**y*SX)/2
        right = (ID+a*SZ+b*(-1)**z*(SX if x == 0 else SY))/2
        value = np.kron(left, right)/8
        if singular:
            flag = np.array([1., 0.]) if x == 0 else np.array([3., 4.])/5
            value = np.kron(value, np.outer(flag, flag))
        out[x, y, z] = value
    return out


def aggregate(blocks, mask):
    by = {}
    for x, block in blocks.items():
        a = projlabel(mask, x)
        by[a] = by.get(a, 0)+block
    return by


def info(blocks):
    marginal = sum(blocks.values())
    assert abs(np.trace(marginal)-1) < EPS
    assert min(np.linalg.eigvalsh(marginal)) > EPS
    rlog = logm(marginal)
    q = {mask: aggregate(blocks, mask) for mask in range(8)}
    logq = {mask: {tag: logm(a) for tag, a in q[mask].items()} for mask in q}
    logs = {mask: {x: rlog-logq[mask][projlabel(mask, x)] for x in BITS}
            for mask in q}
    h = {mask: sum(np.trace(blocks[x] @ logs[mask][x]).real for x in BITS)
         for mask in q}
    return marginal, q, logq, logs, h


def check_example():
    blocks = make_source()
    R, q, logq, L, h = info(blocks)
    a = .5
    s = get_parameter(a)
    r = sqrt(a*a+s*s)
    assert 19/40 < s < 12/25
    assert abs(log(2)+entropy(r)-2*entropy(a)) < EPS
    assert len(set(np.linalg.eigvalsh(R).round(12))) == 2
    for mask in range(1, 8):
        loss = h[mask]-mask.bit_count()*h[1]
        assert abs(loss) < EPS if mask in FACE else loss > 1e-6
    assert abs(h[1]-entropy(a)) < EPS

    for x in BITS:
        assert norm(L[3][x] @ L[5][x]-L[5][x] @ L[3][x]) > .05
    I = np.eye(R.shape[0])
    Lc = [{x: L[1][x]-h[1]*I for x in BITS},
          {x: L[3][x]-h[3]*I for x in BITS},
          {x: L[5][x]-L[1][x]-(h[5]-h[1])*I for x in BITS}]
    cov = np.array([[sum(np.trace(blocks[x] @ A[x] @ B[x]).real for x in BITS)
                     for B in Lc] for A in Lc])
    alpha = np.arctanh(a)
    gamma = np.arctanh(r)
    target = np.array([[alpha**2*(1-a*a), alpha*gamma*a*(1-r*r)/r],
                       [alpha*gamma*a*(1-r*r)/r, gamma**2*(1-r*r)]])
    assert norm(cov[:2, :2]-target) < EPS
    assert norm(cov[:2, 2]) < EPS
    assert min(np.linalg.eigvalsh(cov)) > .01
    sample = [(-1, 1, 2), (1, -1, 2), (1, 3, -2), (3, 1, -2)]
    for i, (g, h, l) in enumerate(sample):
        assert tuple(j for j, v in enumerate((g,h,g+l,h+l)) if v < 0) == (i,)
        assert min(map(abs, (g,h,g+l,h+l))) == 1
    return s, cov


def check_refactor(singular):
    blocks = make_source(singular)
    R, q, logq, logs, _ = info(blocks)
    nside = R.shape[0]
    rlog = logm(R)
    I = np.eye(nside)
    roots = {x: root(r) for x, r in blocks.items()}
    # Three orders include distinct and repeated incomparable generators.
    words = [
        ((1, .71), (3, -.43), (5, .59), (7, -.21), (3, .38)),
        ((7, .9), (5, .2), (3, -.6)),
        ((5, -.75), (3, 1.2), (1, .37), (5, -.3)),
    ]
    support_checks = 0
    phase_checks = 0
    ratios = np.zeros(4)
    for J in FACE:
        pi = {a: support(r) for a, r in q[J].items()}
        if singular:
            assert all(abs(np.trace(p)-4) < EPS for p in pi.values())
        for F in FACE:
            comms = 0j
            for x, r in blocks.items():
                comms += np.trace(r @ (logs[J][x] @ logs[F][x]-logs[F][x] @ logs[J][x]))
                defect = logs[J][x]+logs[F][x]-logs[J|F][x]-logs[J&F][x]
                assert norm(defect @ roots[x]) < EPS
                support_checks += 1
            assert abs(comms) < EPS

        for word in words:
            common = {}
            residual = {}
            for x in BITS:
                tag = projlabel(J, x)
                common[tag] = sum(t*logs[J&F][x] for F, t in word)
                residual[x] = sum(t*(logs[F][x]-logs[J&F][x]) for F, t in word)
                assert norm((I-pi[tag]) @ residual[x] @ roots[x]) < EPS
                support_checks += 1
            for tag in q[J]:
                fiber = [x for x in BITS if projlabel(J, x) == tag]
                drift = sum(residual[x] @ blocks[x]-blocks[x] @ residual[x] for x in fiber)
                assert norm(drift) < EPS
                assert abs(np.trace(q[J][tag] @ (common[tag] @ logq[J][tag]
                                                 -logq[J][tag] @ common[tag]))) < EPS
                support_checks += 1

            for delta in (1/7, 1/13, 1/25, 1/53, 1/101):
                test_angle = .63
                U = {tag: unitary(B, delta) for tag, B in common.items()}
                sum_trim_cov = {tag: np.zeros_like(R) for tag in q[J]}
                overlap, overlap_new = 0j, 0j
                leak = 0.
                for x, r in blocks.items():
                    tag = projlabel(J, x)
                    V = I
                    for F, t in word:
                        V = V @ unitary(logs[F][x], delta*t)
                    W = unitary(residual[x], delta)
                    UW = U[tag] @ W
                    overlap += np.trace(r @ V.conj().T @ UW)
                    Vtest = unitary(logs[J][x], delta*test_angle) @ V
                    log_rot = U[tag] @ logq[J][tag] @ U[tag].conj().T
                    Ttest = unitary(rlog, delta*test_angle) @ unitary(
                        log_rot, -delta*test_angle) @ UW
                    overlap_new += np.trace(r @ Vtest.conj().T @ Ttest)
                    trim = pi[tag] @ W
                    sum_trim_cov[tag] += trim @ r @ trim.conj().T
                    leak += norm((I-pi[tag]) @ W @ roots[x])**2
                    phase_checks += 1

                cov_error = max(norm(sum_trim_cov[t]-q[J][t]) for t in q[J])
                ratios = np.maximum(ratios, [abs(overlap-1)/delta**3,
                                              abs(overlap_new-1)/delta**3,
                                              cov_error/delta**2, leak/delta**4])
    assert max(ratios) < 2.0
    return support_checks, phase_checks, ratios


if __name__ == "__main__":
    s, covariance = check_example()
    print("example root/covariance", s, covariance.tolist())
    for singular in (False, True):
        counts = check_refactor(singular)
        print("PASS", "singular" if singular else "faithful", *counts)
