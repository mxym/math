#!/usr/bin/env python3
"""Exact public-design and known reset-law checks on toy rings."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb


def mul(a, b, p):
    n = len(a)
    z = [0] * n
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            t = i + j
            z[t % n] += (1 if t < n else -1) * x * y
    return tuple(x % p for x in z)


def adj(a, p):
    return (a[0],) + tuple(-x % p for x in a[:0:-1])


def unit(i, n):
    return tuple(int(j == i) for j in range(n))


def rank(rows, p, n):
    basis = {}
    for row in rows:
        v = list(row)
        for i in range(n):
            if not v[i]:
                continue
            if i not in basis:
                c = pow(v[i], -1, p)
                basis[i] = [x * c % p for x in v]
                break
            c, w = v[i], basis[i]
            for j in range(i, n):
                v[j] = (v[j] - c * w[j]) % p
    return len(basis)


def public_rows(a, p):
    n = len(a[0])
    return [mul(adj(x, p), unit(i, n), p) for x in a for i in range(n)]


def supported(v, mask):
    return all(x == 0 or (mask >> i) & 1 for i, x in enumerate(v))


def form_the_ideals(p, n):
    """No polynomial factor code: directly enumerate the principal ideals."""
    words = list(product(range(p), repeat=n))
    return tuple(sorted({frozenset(mul(v, w, p) for w in words)
                         for v in words}, key=lambda x: (len(x), sorted(x))))


def dim(J, p):
    d, size = 0, len(J)
    while size > 1:
        size, rem = divmod(size, p)
        assert not rem
        d += 1
    return d


def verify_rank(p, n, mask_list, ell=2, k=1):
    ideals = form_the_ideals(p, n)
    words = list(product(range(p), repeat=n))
    g = len(ideals).bit_length() - 1
    assert 2**g == len(ideals)
    fs = n // g
    dims = {J: dim(J, p) for J in ideals}
    masks = tuple(mask_list)
    accum = [0]*len(masks)
    event = [0]*len(masks)
    nopt = [0]*len(masks)
    designs = 0
    for a in product(words, repeat=ell*k):
        if k == 1:
            rows = public_rows(a, p)
        else:
            columns = [public_rows(a[j::k], p) for j in range(k)]
            rows = [sum(r, ()) for r in zip(*columns)]
        designs += 1
        for i, m in enumerate(masks):
            r = m.bit_count()
            D = r-rank([v for j, v in enumerate(rows) if (m >> j) & 1], p, n*k)
            assert D >= max(0, r-k*n)
            accum[i] += p**D
            event[i] += int(D > 0)
            nopt[i] += int(D > max(0,r-k*n))
    for w, total, failed, not_opt in zip(masks, accum, event, nopt):
        r = w.bit_count()
        dim_m = {}
        counts = {}
        for J in ideals:
            dims_by_row = [dim([v for v in J if supported(v, w >> (i*n))], p)
                           for i in range(ell)]
            d = dim_m[J] = sum(dims_by_row)
            assert d <= r*dims[J]//n
            for i, Di in enumerate(dims_by_row):
                m = dims[J]
                for t in range(n):
                    c = sum((w >> (i*n+(j+t)%n)) & 1 for j in range(m))
                    assert Di <= c
            counts[J] = p**d - sum(counts[I] for I in counts if I < J)
            assert counts[J] >= 0
        assert sum(counts.values()) == p**r
        exact = sum(F(counts[J],p**(k*dims[J])) for J in ideals)
        assert F(total,designs) == exact
        rational_moment = sum(F(comb(g,s))*F(p)**(-((abs(r-k*n)*s+g-1)//g))
                              for s in range(g+1))
        assert exact / p**max(0,r-k*n) <= rational_moment
        assert F(not_opt,designs) <= (rational_moment-1)/(p-1)
        bound = min(1,sum(F(comb(g,s))*F(p)**(r*s//g-k*s*fs)
                          for s in range(1,g+1)))
        assert F(failed,designs) <= bound
    return designs*len(masks),len(masks)


def projected_group(a, m, q):
    n = len(a[0])
    return {tuple(z for i,z in enumerate(sum((mul(x,s,q) for x in a),()))
                  if (m >> i)&1)
            for s in product(range(q),repeat=n)}


def exact_reset(q,a,m,noise):
    """TV against uniform with a specified active-digit noise distribution."""
    I = projected_group(a,m,q)
    r = m.bit_count()
    got = Counter()
    for v in I:
        for z,prob in noise:
            got[tuple((x+y)%q for x,y in zip(v,z))] += prob/F(len(I))
    u = F(1,q**r)
    return (sum(abs(t-u) for t in got.values())+(q**r-len(got))*u)/2


def reset_cases():
    checks = 0
    for q,ps in [(9,(3,)),(15,(3,5)),(25,(5,))]:
        for a in [((1,0),(2,1)),((3,1),(3,0)),((0,0),(0,1)),
                  ((5,0),(3,0)),((0,0),(0,0)),((9,4),(3,7))]:
            for m in range(16):
                I = projected_group(a,m,q)
                r = m.bit_count()
                surj = len(I) == q**r
                assert surj == all(
                    rank([x for j,x in enumerate(public_rows(a,p)) if (m>>j)&1],p,2)==r
                    for p in ps)
                if (1 <= r <= 3) and q <= 15:
                    upper = 1-F(len(I),q**r)
                    c = tuple(range(r))
                    assert exact_reset(q,a,m,[(c,F(1))])==upper
                    assert exact_reset(q,a,m,[(c,F(1,3)),((1,)*r,F(2,3))])<=upper
                checks += 1
    return checks


def count_dp():
    checked = 0
    for theta in [(F(1,3),F(2,3),F(6,7),F(7,11)),(F(0),F(2,3),F(1),F(4,5)),
                  (F(1,2),)*4]:
        D = [F(1)]
        for t in theta:
            D = [(D[i]*(1-t) if i < len(D) else 0)
                 +(D[i-1]*t if i else 0) for i in range(len(D)+1)]
        brute = [F(0)]*5
        for m in product((0,1),repeat=4):
            mass=F(1)
            for bit,t in zip(m,theta):
                mass*=t if bit else 1-t
            brute[sum(m)]+=mass
            checked+=1
        assert D==brute and sum(D)==1
    return checked


def main():
    A=verify_rank(3,2,range(16))
    B=verify_rank(5,2,range(16))
    masks=sorted(set([0,255,15,240,85,170,51,204,23,127,128]+
                     [i for i in range(256) if i.bit_count()==2][::2]))
    C=verify_rank(3,4,masks)
    E=verify_rank(3,1,range(8),3,2)
    print("PASS design/mask pairs, mask exact moments, and composite/reset/DP:",
           tuple(sum(x) for x in zip(A,B,C,E)), reset_cases(), count_dp())


if __name__ == "__main__":
    main()
