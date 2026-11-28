#!/usr/bin/env python3
"""Exact rational stress checks for stable soft circuit compression."""
from fractions import Fraction as Q
from random import Random

if not __debug__:
    raise RuntimeError("Run this checker with normal Python, not -O.")


def eye(n):
    return [[Q(i == j) for j in range(n)] for i in range(n)]


def transpose(a):
    return list(zip(*a))


def mv(a, x):
    return [sum(c * z for c, z in zip(row, x)) for row in a]


def apply(a, b):
    return [mv(transpose(b), row) for row in a]


def diag(x):
    return [[q if i == j else 0 for j in range(len(x))] for i, q in enumerate(x)]


def rotate_pair(a, b, h=2):
    c = Q(1 - h * h, 1 + h * h)
    s = Q(2 * h, 1 + h * h)
    return c * a + s * b, -s * a + c * b


def rand_orth(n, ran):
    v = eye(n)
    for _ in range(n + 2):
        i, j = ran.sample(range(n), 2)
        h = ran.choice([-3, -2, 2, 3, 4])
        v[i], v[j] = list(map(list, zip(*
            [rotate_pair(a, b, h) for a, b in zip(v[i], v[j])])))
    return v


def norm(a):
    return sum(z * z for z in a)


def dist(a, b):
    return norm([j - k for j, k in zip(a, b)])


def flat(a):
    return [c for row in a for c in row]


def scalar_tests(ran):
    phases = [(Q(1), Q(0)), (0, Q(1)), (-1, 0), (0, -1),
              (Q(3, 5), Q(4, 5)), (Q(-5, 13), Q(12, 13))]
    cases = 0
    ties = 0
    sparse_comparators = 0
    for _ in range(720):
        k = ran.randint(1, 6)
        m = 4 * k + ran.randint(0, 4)
        n = m + ran.randint(0, 9)
        aa = [ran.randint(0, 8) for _ in range(n)]
        xx = [ran.randint(0, 8) for _ in range(n)]
        if cases % 7 == 0:
            idx = set(ran.sample(range(n), k))
            xx = [a if j in idx else 0 for j, a in enumerate(xx)]
        lmb = sorted(aa, reverse=True)[m] if m < n else 0
        ties += aa.count(lmb) > 1 and lmb > 0
        pa = [ran.choice(phases) for _ in aa]
        px = [ran.choice(phases) for _ in aa]
        a = flat([[aa[i] * t for t in pa[i]] for i in range(n)])
        b = flat([[max(0, aa[i] - lmb) * t for t in pa[i]] for i in range(n)])
        x = flat([[xx[i] * t for t in px[i]] for i in range(n)])
        tail2 = norm(sorted(xx, reverse=True)[k:])
        assert sum(u > lmb for u in aa) <= m
        assert norm(b) <= norm(a)
        assert dist(b, x) <= (1 + Q(4*k, m)) * dist(a, x) + 5 * tail2
        if not tail2:
            assert dist(b, x) <= (1 + Q(k, m-2*k)) * dist(a, x)
            sparse_comparators += 1
        cases += 1
    assert ties > 0 and sparse_comparators > 100
    return cases, ties, sparse_comparators


def svd_exact_tests(ran):
    cases = 0
    for j in range(90):
        k = 1 if j < 60 else 2
        m = 4 * k + j % 3
        n = m + 2
        s = sorted([ran.randrange(8) for _ in range(n)], reverse=True)
        z = sorted([ran.randrange(7) for _ in range(n)], reverse=True)
        if j % 5 == 0:
            z[k:] = [0] * (n-k)
        sh = [max(0, r - s[m]) for r in s]
        u, v, ux, vx = (rand_orth(n, ran) for _ in range(4))

        def rejoin(l, d, r):
            return apply(apply(l, diag(d)), transpose(r))

        a, b, x = rejoin(u, s, v), rejoin(u, sh, v), rejoin(ux, z, vx)
        af, bf, xf = map(flat, (a, b, x))
        assert norm(af) == norm(s) and norm(bf) == norm(sh) and norm(xf) == norm(z)
        alpha = 1 + Q(4*k, m)
        assert dist(bf, xf) <= alpha * dist(af, xf) + 5 * norm(z[k:])
        aligned_bound = sum(zi * (alpha*si-bi) for zi, si, bi in zip(z, s, sh))
        actual_trace = sum(xi * (alpha*ai-bi) for xi, ai, bi in zip(xf, af, bf))
        assert abs(actual_trace) <= aligned_bound
        if norm(z[k:]) == 0:
            assert dist(bf, xf) <= (1 + Q(k, m-2*k)) * dist(af, xf)
        # From the dilation's positive eigenvectors, whose second half has
        # matching right singular vectors. Product of two 1/sqrt(2)'s cancels 2.
        ut, vt = transpose(u), transpose(v)
        rebuilt = [[sum(sh[i]*ut[i][p]*vt[i][q] for i in range(n))
                    for q in range(n)] for p in range(n)]
        assert rebuilt == b
        cases += 1
    return cases


def comparator_lower_bounds():
    n = 0
    for k in range(1, 9):
        for s in range(2, 10):
            m = s*s*k
            # Scale by sqrt(k) to keep the entire check rational.
            old_a = [Q(k, m+k)] * (m+k)
            x = [0]*m + [1]*k
            out = [Q(i+2, 17) for i in range(m)] + [0]*k
            assert dist(old_a, x) == Q(m*k, m+k)
            assert dist(out, x) / dist(old_a, x) >= 1 + Q(k, m)
            a = [Q(1, s+1)] * (m+k)
            hard = a[:m] + [0]*k
            rat = dist(hard, x) / dist(a, x)
            assert rat == 1 + Q(1, s) + Q(1, 2*s*s)
            n += 1
    return n


def trajectory(ran):
    T, k, n = 4, 1, 42
    m = 8*k*T
    checks = 0
    positive = 0
    for j in range(18):
        a = [Q(1)] + [Q(0)] * (n-1)
        b = a[:]
        tails = Q(0)
        for t in range(T):
            if t == 0:
                schedule = [(l, l+1) for l in range(n-1)]
            else:
                schedule = [tuple(ran.sample(range(n), 2)) for _ in range(n)]
            for l, p in schedule:
                h = ran.choice([2, 3, 4])
                a[l], a[p] = rotate_pair(a[l], a[p], h)
                b[l], b[p] = rotate_pair(b[l], b[p], h)
            lmb = sorted(map(abs, b), reverse=True)[m]
            positive += lmb > 0
            b = [(1 if z > 0 else -1) * max(0, abs(z)-lmb) for z in b]
            tail2 = norm(sorted(map(abs, a), reverse=True)[k:])
            tails += tail2
            assert sum(bool(x) for x in b) <= m
            assert norm(b) <= 1 and norm(a) == 1
            assert dist(a, b) <= 9 * tails
            checks += 1
    assert positive >= 18
    return checks, positive


def endpoint(ran):
    cases = 0
    for n in range(3, 7):
        for e in range(3, 11):
            for bit in (0, 1):
                # An exact acceptance split with small error, followed by
                # mixing inside the two accept eigenspaces.
                q = eye(n)
                h = 1 << e
                if bit:
                    h = Q(h+1, h-1)
                q[0], q[1] = list(map(list, zip(*
                    [rotate_pair(a, b, h) for a, b in zip(q[0], q[1])])))
                for _ in range(4):
                    i, j = ran.sample(range(n), 2)
                    if (i ^ j) & 1:
                        continue
                    q[i], q[j] = list(map(list, zip(*
                        [rotate_pair(a, b) for a, b in zip(q[i], q[j])])))
                zero = [1] + [0]*(n-1)
                qc = mv(q, zero)
                prob = norm(qc[1::2])
                ref = [(-1)**i * c for i, c in enumerate(qc)]
                assert norm(qc) == 1
                u = mv(transpose(q), ref)
                # The two ancilla-H factors produce a common denominator 2.
                output = [Q(a+b, 2) for a, b in zip(zero, u)] + [
                          Q(a-b, 2) for a, b in zip(zero, u)]
                ideal = ([0]*n + zero) if bit else (zero + [0]*n)
                err = prob if not bit else 1-prob
                assert err <= Q(1, 8)
                assert norm(output) == 1 and norm(output[n:]) == prob
                assert dist(output, ideal) == 2 * err
                cases += 1
    return cases


def main():
    ran = Random(961345)
    vals = scalar_tests(ran)
    mats = svd_exact_tests(ran)
    lowers = comparator_lower_bounds()
    evo = trajectory(ran)
    ends = endpoint(ran)
    assert vals[0] == 720 and mats == 90 and lowers == 64 and evo[0] == 72 and ends == 64
    print("PASS", vals, "scalar (total, ties, exact k);", mats, "spectral;",
          lowers, "lower comparators;", evo, "trajectory (steps, shrink);",
          ends, "ancilla endpoints")


if __name__ == "__main__":
    main()
