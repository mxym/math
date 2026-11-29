#!/usr/bin/env python3
"""Exact checks for supplied cyclotomic Gaussian form equivalence, no sampling."""
from fractions import Fraction as Q
from itertools import product
from math import lcm


def signature_checks(G, add):
    def sub(a, b):
        return add(a, next(x for x in G if add(b, x) == G[0]))

    def record(vals):
        norm = {g: Q(v, sum(vals)) for g, v in zip(G, vals)}
        sig = {i: tuple(norm[sub(i, h)] for h in G) for i in G}
        H = {a for a in G if all(norm[add(i, a)] == norm[i] for i in G)}
        for i in G:
            assert {j for j in G if sig[i] == sig[j]} == {add(i, h) for h in H}
        return norm, sig, H

    pairs, masks = 0, 0
    rows = [record(vals) for vals in product(range(1, 4), repeat=len(G))]
    for w, ws, _ in rows:
        for v, vs, Hv in rows:
            translations = {d for d in G if all(w[g] == v[add(g, d)] for g in G)}
            matched = {(i, j) for i in G for j in G if ws[i] == vs[j]}
            assert matched == {(i, add(i, d)) for i in G for d in translations}
            if translations:
                d = next(iter(translations))
                assert translations == {add(d, h) for h in Hv}
                assert {i for i, j in matched} == set(G) == {j for i, j in matched}
            pairs += 1
            masks += len(matched)
    return pairs, masks


class Dyadic:
    """Arithmetic over Q[X]/(X^n+1), n an explicit small power of two."""

    def __init__(self, n):
        self.n = n
        self.mod = 2 * n
        self.G = tuple(range(1, n, 2))
        self.one = self.pow(0)

    def place(self, g):
        g %= self.mod
        return min(g, self.mod - g)

    def pow(self, i):
        q, r = divmod(i, self.n)
        return tuple((-1 if q % 2 else 1) if j == r else 0 for j in range(self.n))

    def prod(self, a, b):
        t = [0] * self.n
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    if y:
                        k = i + j
                        t[k % self.n] += x * y * (1 if k < self.n else -1)
        return tuple(t)

    def conj(self, a, g):
        t = [0] * self.n
        for i, x in enumerate(a):
            j, k = divmod(i * g, self.n)
            t[k] += x * (1 if j % 2 == 0 else -1)
        return tuple(t)

    def trace_pairs(self, a, b, w):
        c = self.prod(a, self.conj(b, -1))
        c0 = self.conj(c, -1)
        c = tuple(x + y for x, y in zip(c, c0))
        out = [0] * self.n
        for g, weight in zip(self.G, w):
            gs = self.conj(c, g)
            for i, x in enumerate(gs):
                out[i] += weight * x
        return tuple(out)


def exact_forms(n):
    A = Dyadic(n)
    one = A.one
    powers = [A.pow(i) for i in range(n)]
    base = [1] * len(A.G)
    a = tuple([2, 1] + [0] * (n - 2))
    ainv = tuple(Q((-1)**k * 2**(n-1-k), 2**n + 1) for k in range(n))
    assert A.prod(a, ainv) == one
    b = A.prod(a, A.conj(ainv, -1))
    assert A.prod(b, A.conj(b, -1)) == one
    u = tuple(x+y for x, y in zip(one, A.pow(n//2)))
    assert A.prod(u, A.conj(u, -1)) == tuple(2*x for x in one)

    stock, averaged = 0, 0
    for t in (Q(1, 2), Q(4, 9), Q(9, 16)):
        for marked in A.G:
            w = tuple(t if g == marked else 1 for g in A.G)
            for i, j in [(0, 0), (0, 1), (0, n-1), (2, 3), (n//2, n//2),
                         (1, 1), (0, n//2), (n//2-1, n//2+1)]:
                value = A.trace_pairs(powers[i], powers[j], w)
                total = [0]*n
                for h in A.G:
                    v = A.conj(value, h)
                    total = [x+y for x, y in zip(total, v)]
                assert tuple(total) == tuple(sum(w)*x for x in
                                             A.trace_pairs(powers[i], powers[j], base))
                averaged += 1
            for delta in A.G:
                v = tuple(t if g == A.place(marked * delta) else 1 for g in A.G)
                for orientation in (-1,1):
                    gamma = pow(delta, -1, 2*n) * orientation
                    U = A.prod(b, A.conj(A.conj(b, -1), gamma))

                    def tr(x):
                        return A.prod(U, A.conj(x, gamma))

                    # Clear the one common denominator before form arithmetic.
                    den = lcm(*(Q(x).denominator for x in U))
                    transformed = [tuple(int(den*x) for x in tr(e)) for e in powers]
                    wn = [int(t.denominator*x) for x in w]
                    vn = [int(t.denominator*x) for x in v]
                    # Full small matrices; four deterministic entries per row at n=16.
                    for i in range(n):
                        js = range(n) if n <= 8 else ((i+k) % n for k in (0,1,3,8))
                        for j in js:
                            assert tuple(den**2*x for x in
                                         A.trace_pairs(powers[i], powers[j], wn)) == A.trace_pairs(
                                transformed[i], transformed[j], vn)
                            stock += 1

    # Test non-unit spherical similarity on a fixed, translated aperiodic shape.
    w = [2, 3] + [4] * (len(A.G)-2)
    delta = A.G[-1]
    ob = {A.place(g * delta): Q(x,2) for g,x in zip(A.G,w)}
    v = [ob[g] for g in A.G]
    gamma = pow(delta, -1, 2*n)
    for i in range(n):
        for j in range(n):
            assert A.trace_pairs(powers[i], powers[j], w) == A.trace_pairs(
                A.prod(u, A.conj(powers[i], gamma)),
                A.prod(u, A.conj(powers[j], gamma)), v)
            stock += 1

    return stock, averaged


def periodic_and_nonrational():
    K = Dyadic(16)
    w = [1 if g % 8 in (1,7) else 2 for g in K.G]
    p = [K.pow(i) for i in range(K.n)]
    u = [tuple(-x for x in e) if i % 4 == 2 else e for i,e in enumerate(p)]
    assert p[0] == u[0] and p[1] == u[1] and p[2] != u[2]
    for i in range(K.n):
        for j in range(K.n):
            assert K.trace_pairs(p[i],p[j],w) == K.trace_pairs(u[i],u[j],w)

    K = Dyadic(4)
    a = (2,1,0,0)
    norm = K.prod(a, K.conj(a,-1))
    w = [K.conj(norm,g) for g in K.G]
    assert w[0] != w[1]
    for i in range(K.n):
        for j in range(K.n):
            original, result = [0]*K.n, [0]*K.n
            for g,wg in zip(K.G,w):
                basisw = [int(g == q) for q in K.G]
                bb = K.prod(wg,K.trace_pairs(K.pow(i),K.pow(j),basisw))
                original = [x+y for x,y in zip(original,bb)]
                bb = K.trace_pairs(K.prod(a,K.pow(i)), K.prod(a,K.pow(j)),basisw)
                result = [x+y for x,y in zip(result,bb)]
            assert original == result
    return 16**2+4**2


def split_label_check(n, q):
    # This only checks formal support patterns in small supplied split rings.
    root = next(x for x in range(2,q) if pow(x,n,q) == q-1)
    units = list(range(1,2*n,2))
    assert len({pow(root,i,q) for i in units}) == n
    for mask in range(1 << (n//2)):
        P = Dyadic(n)
        H = {g for i,g in enumerate(P.G) if mask >> i & 1}
        A = H | {2*n-h for h in H}
        if 1 not in A or any(i*j % (2*n) not in A for i in A for j in A):
            continue
        labels = {pow(root,i,q) for i in A}
        st = {j for j in units if {pow(x,j,q) for x in labels} == labels}
        assert st == A
        assert {P.place(j) for j in st} == H
        yield 1


def main():
    pairs=relations=0
    for n in (2,3,4,5):
        a,b=signature_checks(tuple(range(n)),lambda x,y:(x+y)%n)
        pairs+=a
        relations+=b
    a,b=signature_checks(tuple(range(4)),lambda x,y:x^y)
    pairs+=a
    relations+=b
    stock,avg=map(sum,zip(*(exact_forms(n) for n in (4,8,16))))
    split=sum(sum(split_label_check(n,q)) for n,q in ((4,17),(8,17),(16,97)))
    print("PASS signature pairs/blocks, Gram entries/averages, scope fixtures, split subgroups:",
          pairs,relations,stock,avg,periodic_and_nonrational(),split)


if __name__ == "__main__":
    main()
