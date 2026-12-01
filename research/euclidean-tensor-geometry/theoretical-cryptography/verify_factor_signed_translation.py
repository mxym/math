#!/usr/bin/env python3
"""Exact signed-translation groups of the two actual 15/16 detectors."""


def bit(x, i):
    return (x >> i) & 1


def t11(x):
    return x ^ ((bit(x, 2) & bit(x, 12)) << 4) ^ ((bit(x, 1) & bit(x, 5)) << 10)


def t12(x):
    return x ^ ((bit(x, 4) & bit(x, 10)) << 9) ^ ((bit(x, 0) & bit(x, 3)) << 5) ^ ((bit(x, 13) & bit(x, 14)) << 12)


def detector(x, shear):
    x1, x2, x3, x6 = (bit(x, i) for i in (1, 2, 3, 6))
    t = bit(x, 12)
    a = bit(x, 4) ^ ((x2 & t) if shear else 0)
    t ^= (bit(x, 13) & bit(x, 14)) if shear else 0
    r = bit(x, 11) ^ ((bit(x, 0) ^ (x1 & t)) & bit(x, 14))
    u = a & r
    f = (x1 & x3 & u) if shear else 0
    v = (x1 & u) ^ (x6 << 10) ^ (u << 12)
    if shear:
        v ^= ((x2 & u) << 4) ^ (f << 5) ^ ((a & x6) << 9) ^ (f << 10)
    return v, bit(x, 7) ^ (x2 & r)


def walsh_support(v):
    h = 1
    while h < len(v):
        for i in range(0, len(v), 2 * h):
            for j in range(i, i + h):
                x, y = v[j], v[j + h]
                v[j], v[j + h] = x + y, x - y
        h *= 2
    return [j for j, c in enumerate(v) if c]


def add(basis, x):
    while x:
        i = x.bit_length() - 1
        if i not in basis:
            basis[i] = x
            return
        x ^= basis[i]


def parity(x):
    return x.bit_count() & 1


def subs(mask):
    u = mask
    while True:
        yield u
        if not u:
            break
        u = (u - 1) & mask


def main():
    N = 1 << 15
    v = [((x ^ (x << 11)) * 1597334677 % 4001) - 2000 for x in range(N)]
    for mode, sites in ((False, (3, 5, 7, 8, 9, 10, 13)),
                        (True, (5, 7, 8, 9, 10))):
        H = sum(1 << i for i in sites)
        T = [detector(x, mode) for x in range(N)]
        basis = {}
        census = []
        for i in range(15):
            if not any(z >> i & 1 for z, _ in T):
                continue
            s = walsh_support([(-1) ** (z >> i & 1) for z, _ in T])
            for y in s:
                add(basis, y)
            census.append((i, len(s)))
        s = walsh_support([(-1) ** p for _, p in T])
        for y in s:
            add(basis, y ^ s[0])
        assert len(basis) == 15 - len(sites)
        assert all(not a & H for a in basis.values())
        for x, (z, p) in enumerate(T):
            assert T[x ^ z] == (z, p)
            for i in sites:
                assert T[x ^ (1 << i)] == (z, p ^ (i == 7))
            if mode:
                y = t12(t11(x))
                e, q = detector(y, False)
                assert (x ^ z, p) == (t11(t12(y ^ e)), q)
        total = sum((-1) ** p * v[x] * v[x ^ z] for x, (z, p) in enumerate(T))
        total_new = 0
        for x in subs(N - 1 - H):
            z, p = T[x]
            y = x ^ z
            outside = (y & ~H)
            if x > outside:
                continue
            a = sum((-1) ** (p ^ bit(t, 7)) * v[x ^ t] * v[y ^ t] for t in subs(H))
            total_new += a * (1 if x == outside else 2)
        assert total_new == total
        print("shear" if mode else "original", "maximal axes", sites,
              "quotient", N >> len(sites), "coordinate support census", census,
              "signed control dot", total)


if __name__ == "__main__":
    assert __debug__
    main()
