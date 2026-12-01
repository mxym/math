#!/usr/bin/env python3
"""Rational regression for FactorMovingHeisenbergSectors.md."""
from fractions import Fraction as F


def mat(m, n, fn):
    return [[F(fn(i, j)) for j in range(n)] for i in range(m)]


def ident(n):
    return mat(n, n, lambda i, j: i == j)


def tr(A):
    return [list(col) for col in zip(*A)]


def mm(A, B):
    n = len(B[0])
    return mat(len(A), n, lambda i, j: sum(a * B[k][j] for k, a in enumerate(A[i]) if a))


def rref(A, n):
    a = [row[:] for row in A]
    piv = []
    for j in range(n):
        i = len(piv)
        p = next((k for k in range(i, len(a)) if a[k][j]), None)
        if p is None:
            continue
        a[p], a[i] = a[i], a[p]
        di = a[i][j]
        a[i] = [u / di for u in a[i]]
        for k in range(len(a)):
            if k != i and a[k][j]:
                t = a[k][j]
                a[k] = [u - t * v for u, v in zip(a[k], a[i])]
        piv.append(j)
    return a, piv


def null(A, n):
    red, piv = rref(A, n)
    free = [i for i in range(n) if i not in piv]
    idx = {p: i for i, p in enumerate(piv)}
    return mat(n, len(free), lambda i, j: -red[idx[i]][free[j]] if i in idx else i == free[j])


def cols(A, js):
    return [[row[j] for j in js] for row in A]


def span(A):
    return cols(A, rref(A, len(A[0]))[1])


def solve(A, B):
    n, b = len(A[0]), len(B[0])
    red, piv = rref([u + v for u, v in zip(A, B)], n)
    assert len(piv) == n
    assert all(not any(row[n:]) for row in red[n:])
    return [row[n:n+b] for row in red[:n]]


def cat(A, B):
    return [u + v for u, v in zip(A, B)]


def bit(x, b):
    return x >> b & 1


def sgn(x):
    return 1-2*(x.bit_count() & 1)


N = 16


def permutation(p):
    return mat(N, N, lambda i, j: i == p(j))


def cx(c, t):
    return permutation(lambda x: x ^ (bit(x, c) << t))


def swap(a, b):
    return permutation(lambda x: x ^ ((bit(x, a) ^ bit(x, b)) * ((1 << a) | (1 << b))))


def frame_h23():
    return mat(N, N, lambda i, j:
               F(sgn((i >> 2) & (j >> 2)), 2) if i & 3 == j & 3 else 0)


def local_ry(a, b):
    R = [[a, -b], [b, a]]
    return mat(N, N, lambda i, j: R[i & 1][j & 1] if i >> 1 == j >> 1 else 0)


def make_word(a, b):
    Z = mat(N, N, lambda i, j: sgn(j & 1) if i == j else 0)
    tf = permutation(lambda x: x ^ (bit(x, 1) * bit(x, 2)))
    G = [None, cx(0, 1), local_ry(a, b), cx(1, 0), cx(0, 1), tf, swap(0, 3)]
    H = frame_h23()
    C = [H, ident(N), H, ident(N), H, ident(N), swap(0, 3)]
    active = [2, 2, 2, 4, 4, 4, 4]
    Gamma = [None] + [mm(mm(C[j-1], G[j]), tr(C[j])) for j in range(1, len(G))]
    # Independent full backward contraction used only as a regression oracle.
    O = [Z]
    for g in G[1:]:
        O.append(mm(mm(tr(g), O[-1]), g))
    B = [mm(mm(c, o), tr(c)) for c, o in zip(C, O)]
    for d, b_ in zip(active, B):
        assert all(b_[x][y] == 0 for x in range(N) for y in range(N) if x // d != y // d)
    return active, Gamma, B, C


def block(A, left, right, x, y):
    return [row[y*right:(y+1)*right] for row in A[x*left:(x+1)*left]]


def run_receiver(Gamma, dims, B0, j, z):
    ranks = [0] * (j + 1)
    splits = []
    # Leaf B0 is supplied. Internal B matrices are never read here.
    def call(t, z_, S):
        left = dims[t]
        r = len(S[0])
        ranks[t] += r
        if not t:
            return mm(block(B0, left, left, z_, z_), S)
        out = dims[t-1]
        steps = []
        U = S
        while len(U[0]):
            v = [row[0] for row in U]
            candidates = cols(Gamma[t], range(z_*left, (z_+1)*left))
            vector = mm(candidates, [[x] for x in v])
            # Exact prefix-mass oracle enumerated in this small regression.
            # The proof evaluates the same oracle by Clifford cross terms.
            lo, hi = 0, N // out
            while hi-lo > 1:
                mid = (lo+hi)//2
                if sum(x[0]**2 for x in vector[lo*out:mid*out]):
                    hi = mid
                else:
                    lo = mid
            assert sum(x[0]**2 for x in vector[lo*out:(lo+1)*out]) > 0
            K = block(Gamma[t], out, left, lo, z_)
            KU = mm(K, U)
            Y = span(KU)
            next_U = mm(U, null(KU, len(U[0])))
            assert len(Y[0]) + len(next_U[0]) == len(U[0])
            ZY = call(t-1, lo, Y)
            steps.append((U, next_U, K, Y, ZY))
            U = next_U
        splits.append((t, r, len(steps)))
        action = mat(left, 0, lambda i, j: 0)
        for before, ker, K, image, image_action in reversed(steps):
            orth = (mm(before, null(mm(tr(ker), before), len(before[0])))
                    if len(ker[0]) else before)
            KI = mm(K, orth)
            image_on_KI = mm(image_action, solve(image, KI))
            other = mm(orth, solve(KI, image_on_KI))
            frames = cat(ker, orth)
            action = mm(cat(action, other), solve(frames, before))
            # Hermiticity is checked as a form in the nonorthogonal basis.
            form = mm(tr(before), action)
            assert form == tr(form)
        return action

    guess = call(j, z, ident(dims[j]))
    assert all(r == dims[j] for r in ranks)
    return guess, splits


def l1(O):
    # Unsigned X^x Z^z basis differs only by phases from Hermitian Pauli.
    return sum(abs(sum(sgn(z & j) * O[j ^ x][j] for j in range(N)))
               for x in range(N) for z in range(N)) / N


def main():
    checks = 0
    for a, b in [(F(3, 5), F(4, 5)), (F(5, 13), F(12, 13)), (F(20, 29), F(21, 29))]:
        active, Gamma, B, C = make_word(a, b)
        values = []
        for j, d in enumerate(active):
            for z in range(N // d):
                pred, sr = run_receiver(Gamma, active, B[0], j, z)
                assert pred == block(B[j], d, d, z, z)
                if j == 1:
                    assert (1, 2, 2) in sr  # singular branches were required
                    assert sum(any(any(r) for r in block(Gamma[j], d, d, w, z))
                               for w in range(N // d)) == 8
                if j == len(active) - 1:
                    values.append(sum(map(sum, pred)) / d)  # conditional all-plus
                checks += 1
        # The last frame is a permutation, so the physical all-plus input
        # has constant weights in all computational sector addresses.
        assert sum(values) / len(values) == sum(map(sum, B[-1])) / N
        # This Fourier check is independent of the internal branch discovery.
        assert (sum(abs(sum(sgn(w & z) * v for z, v in enumerate(values)))
                    for w in range(len(values))) / len(values)) <= l1(B[-1])
    print(f"{checks} full and restricted sector reconstructions, exact active rank at each depth")
    print("singular 8-way sector transitions require just two blocks; final affine Fourier bound passed")


if __name__ == "__main__":
    main()
