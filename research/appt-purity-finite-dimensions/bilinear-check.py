"""Numerical diagnostics for the bilinear and single-quadric proofs.

Run with Python 3 and NumPy. These examples do not certify the universal statements.
"""
from itertools import combinations

import numpy as np

rng = np.random.default_rng(273713)
tol = 1e-8


def rand(*shape):
    return rng.normal(size=shape) + 1j * rng.normal(size=shape)


def unitary(n):
    return np.linalg.qr(rand(n, n))[0]


def singular(x):
    return np.linalg.svd(x, compute_uv=False)


def check_weights():
    # Include singular contractions and highly unequal metric eigenvalues.
    for d in range(3, 10):
        a, b = (np.sort(np.exp(rng.uniform(-3, 2, d))) for _ in range(2))
        for k in range(1, d + 1):
            bound = a[:k] @ b[:k][::-1]
            c = np.zeros((d, d))
            c[:k, :k] = np.eye(k)[::-1]
            assert abs(singular(a[:, None] * c * b).sum() - bound) < tol
            for _ in range(12):
                s = np.ones(d)
                # Distribute mass k among available singular slots.
                s[k:] = 0
                for _ in range(2 * d):
                    i, j = rng.choice(d, size=2, replace=False)
                    s[i], s[j] = (s[i] + s[j]) / 2, (s[i] + s[j]) / 2
                c = (unitary(d) * s) @ unitary(d)
                assert singular(a[:, None] * c * b).sum() >= bound - tol


def check_quadrics():
    for m, n in [(2, 3), (3, 3), (3, 5), (4, 4)]:
        size = m * n
        for _ in range(60):
            q = np.zeros((size, size), complex)
            for i, k in combinations(range(m), 2):
                for j, l in combinations(range(n), 2):
                    x = rand(1)[0]
                    q[i*n+j, k*n+l] = x
                    q[i*n+l, k*n+j] = -x
            q += q.T.copy()
            z = np.kron(rand(m), rand(n))
            assert abs(z.T @ q @ z) < tol
            s = singular(q)
            assert s.sum() >= 4 * s[0] - tol
            # Set the two smallest values first, then impose the sharp boundary.
            b = rng.uniform(0.18, 1.0)
            a, c = rng.uniform((1 - b) ** 2 / 4, b), 1.0
            values = np.ones(size)
            values[:3] = a, b, c
            values[-1] = b + 2 * np.sqrt(a*c)
            x = unitary(size) * np.sqrt(values)
            t = singular(x.T @ q @ x)
            assert t.sum() >= 2 * t[0] - tol
    # Attaining orientation and an immediate failure beyond the threshold.
    # The coordinate minor is 2(z_00 z_11 - z_01 z_10).
    q = np.fliplr(np.diag([1., -1., -1., 1.]))
    v = np.eye(4, dtype=complex)
    v[:, :2] = np.array([[1, 1j], [0, 0], [0, 0], [1, -1j]]) / np.sqrt(2)
    v[:, 2:] = np.eye(4)[:, 1:3]
    for delta in (0., 0.01):
        x = v * np.sqrt([1.5 + delta, .5, .25, 1.])
        t = singular(x.T @ q @ x)
        assert abs(2*t[0] - t.sum() - delta) < tol


def check_support():
    for p in range(3, 17):
        d, e = (p+1)//2, (p+2)//2
        q = d * e - p
        assert q == (p-1)**2 // 4
        # Coefficient matrix of multiplication of two polynomials.
        product = np.eye(p)[:, [i+j for i in range(d) for j in range(e)]]
        assert np.linalg.matrix_rank(product) == p
        x, y = rand(d), rand(e)
        assert np.linalg.norm(product @ np.kron(x, y) - np.convolve(x, y)) < tol
    for m in (3, 4):
        # F(a,b)=a wedge b with the first factor either a hyperplane or C^4.
        a, b = np.eye(4, m) @ rand(m), rand(4)

        def wedge(x, y):
            return np.array([x[i]*y[j] - x[j]*y[i] for i, j in combinations(range(4), 2)])

        u = np.stack([wedge(x, b) for x in np.eye(4)[:m]], axis=1)
        v = np.stack([wedge(a, y) for y in np.eye(4)], axis=1)
        assert np.linalg.matrix_rank(u) == np.linalg.matrix_rank(v) == 3
        assert np.linalg.matrix_rank(np.hstack([u, v])) == 5
        y = wedge(a, b)
        assert abs(y[0]*y[5] - y[1]*y[4] + y[2]*y[3]) < tol


def check_endpoint():
    # A 4 x 4 block-positive example of inertia (5,1) on the exterior square.
    n = 4
    eye = np.eye(n*n).reshape(n, n, n*n)
    f = np.stack([(eye[i, j]-eye[j, i]) / np.sqrt(2)
                  for i, j in combinations(range(n), 2)], axis=1)
    u = (f[:, 0] + f[:, 5]) / np.sqrt(2)
    w = (f @ f.T - 1.5 * np.outer(u, u)) / 4.5
    # For a simple bivector its squared overlap with u is at most 1/2.
    ds = []
    for i in range(n):
        for j in range(i, n):
            z = np.zeros((n, n), complex)
            z[i, j] = 1
            ds.append(z + z.T)
            if i != j:
                ds.append(1j * (z-z.T))
    p = f @ f.T - np.outer(u, u)
    rows = []
    for z in ds:
        dz = np.kron(z, np.eye(n))
        v = p @ dz @ u
        rows.append(np.r_[v.real, v.imag, np.trace(w @ dz).real])
    coeff = np.linalg.svd(np.array(rows).T)[2][-1]
    d = sum(x*z for x, z in zip(coeff, ds))
    t, r = np.linalg.eigh(d)
    left, right = -1/t[-1], -1/t[0]
    assert left < 0 < right
    weights = np.array([right, -left]) / (right-left)
    spectra = []
    for value in [left, right]:
        h = (r * np.sqrt(np.maximum(0., 1 + value*t))) @ r.conj().T
        l = np.kron(h, np.eye(n))
        a = l @ w @ l
        assert abs(np.trace(a) - 1) < tol
        assert np.linalg.norm(p @ l @ l @ u) < tol
        spectra.append(np.linalg.eigvalsh(a)[::-1])
    original = np.linalg.eigvalsh(w)[::-1]
    assert np.min(np.cumsum(weights @ spectra - original)) > -tol


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    for check in (check_weights, check_quadrics, check_support, check_endpoint):
        check()
        print(check.__name__, "passed")
