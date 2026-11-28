#!/usr/bin/env python3
"""Modular product-span evaluator tested against exact matrix words."""
from itertools import product
from math import gcd
from random import Random


def xgcd(a, b):
    aa, bb = a, b
    s, t, u, v = 1, 0, 0, 1
    while b:
        q = a//b
        a, b = b, a-q*b
        s, u = u, s-q*u
        t, v = v, t-q*v
    if a < 0:
        a, s, t = -a, -s, -t
    assert s*aa+t*bb == a
    return a, s, t


def basis_mod(vectors, m, d):
    """Integer full inverse image; no division by a nonunit mod m."""
    rows = [list(v) for v in vectors]
    rows.extend([[m*(i == j) for j in range(d)] for i in range(d)])
    for i in range(d):
        k = next(j for j in range(i,len(rows)) if rows[j][i])
        rows[i], rows[k] = rows[k], rows[i]
        for j in range(i+1,len(rows)):
            if not rows[j][i]:
                continue
            a, b = rows[i][i], rows[j][i]
            g, s, t = xgcd(a,b)
            P, Q = rows[i], rows[j]
            rows[i] = [s*x+t*y for x,y in zip(P,Q)]
            rows[j] = [-(b//g)*x+(a//g)*y for x,y in zip(P,Q)]
        if rows[i][i] < 0:
            rows[i] = [-x for x in rows[i]]
        for j in range(i):
            q = rows[j][i]//rows[i][i]
            rows[j] = [x-q*y for x,y in zip(rows[j],rows[i])]
    assert not any(any(r) for r in rows[d:])
    return tuple(tuple(x % m for x in row) for row in rows[:d])


def eye(d):
    return tuple(int(i==j) for i in range(d) for j in range(d))


def times(a,b,d,m):
    return tuple(sum(a[i*d+k]*b[k*d+j] for k in range(d)) % m
                 for i in range(d) for j in range(d))


def module_power(gens,n,d,m):
    def join(a,b):
        return basis_mod([times(x,y,d,m) for x in a for y in b],m,d*d)
    a = (eye(d),)
    b = basis_mod(gens,m,d*d)
    while n:
        if n&1:
            a = join(a,b)
        n >>= 1
        if n:
            b = join(b,b)
    return a


def gcd_readout(mats,u,v,d,m):
    return gcd(m, *(sum(u[i]*a[i*d+j]*v[j]
                        for i in range(d) for j in range(d))
                    for a in mats))


def raw(gens,n,d,m):
    out = [eye(d)]
    for _ in range(n):
        out = [times(w,a,d,m) for w,a in product(out,gens)]
    return out


def test():
    rng = Random(209105)
    comparisons = 0
    for m in (4,6,8,9,10,12,18,25,27,49):
        for d in (2,3):
            for _ in range(12):
                letters = [tuple(rng.randrange(m) for k in range(d*d)) for a in range(2)]
                u = [rng.randrange(m) for _ in range(d)]
                v = [rng.randrange(m) for _ in range(d)]
                for n in range(7):
                    q = gcd_readout(module_power(letters,n,d,m),u,v,d,m)
                    assert q == gcd_readout(raw(letters,n,d,m),u,v,d,m)
                    comparisons += 1
    # f(a^j)=(g^j-1)/p^j, normalized to length n (including pad transitions).
    probes = 0
    for p in (3,5,7,11,13,17,31,101):
        for z in (2,3,5,7):
            if z % p in (0,1):
                continue
            t = next(i for i in range(1,p) if pow(z,i,p)==1)
            for n in (0, 1, 2, t-1, t, t+1, 7*t, 19*t+2, 2**137, (2**137)*t):
                M=p**3
                result = gcd_readout(module_power([(z,0,0,1),(p,0,0,p)],n,2,M),
                                     (1,-1),(1,1),2,M)
                expected = M if n==0 else p if n % t==0 else 1
                assert result == expected, (p,z,n,result,expected)
                probes += 1
    print(f"composite-ring product-span vs raw words {comparisons}")
    print(f"binary-index exact normalized correction queries {probes}")


if __name__ == "__main__":
    test()
