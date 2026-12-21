#!/usr/bin/env python3
"""Exact symbolic checks of Vaughan splittings, support, and the unit example."""
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt, prod

from check_both_composite import factors
from finite import require, root


@lru_cache(None)
def divisors(n):
    small = [i for i in range(1, isqrt(n)+1) if n % i == 0]
    return tuple(small + [n//i for i in small[::-1] if i*i != n])


@lru_cache(None)
def moebius(n):
    primes = factors(n)
    return (-1)**len(primes) if prod(primes) == n else 0


@lru_cache(None)
def mark(n):
    primes = factors(n)
    return primes[0] if len(primes) == 1 else None


@lru_cache(None)
def logarithm(n):
    # The coefficient of log p is v_p(n), computed by repeated division.
    out = Counter()
    for p in factors(n):
        while n % p == 0:
            n //= p
            out[p] += 1
    return out


def add_to(target, src, k=1):
    for p, val in src.items():
        target[p] += k*val


def nonzero_terms(c):
    return {p: v for p, v in c.items() if v}


def one_leg(N, n, U, D, balanced, stats):
    small, large, extra = Counter(), Counter(), Counter()
    for i in divisors(n):
        m = moebius(i)
        if not m or i > U:
            continue
        add_to(small, logarithm(n//i), m)
        for j in divisors(n//i):
            p = mark(j)
            if j <= U and i*j <= D and p:
                small[p] -= m

    outputs = []
    for u in divisors(n):
        v = n//u
        b, c = Counter(), Counter()
        if u > U:
            for j in divisors(v):
                if j > U and mark(j):
                    b[mark(j)] += 1
        if u > D:
            for h in divisors(u):
                j = u//h
                if max(h, j) <= U and mark(j):
                    require(balanced and h**300 > N**47, ("mu slot", N, n, h, j))
                    c[mark(j)] -= moebius(h)
        add_to(large, b, moebius(u))
        add_to(extra, c)
        require(all(abs(val) <= logarithm(u)[p] for p, val in c.items()),
                ("second coefficient", n, u))
        require(all(val <= logarithm(v)[p] for p, val in b.items()),
                ("first coefficient", n, v))
        for kind, coefs, scale in [(1,b,moebius(u)), (2,c,1)]:
            if not scale or not nonzero_terms(coefs):
                continue
            if balanced:
                for x in (u,v):
                    require((3*x)**3 >= N and x**3 <= N*N, ("support", N,n,u,v))
            else:
                require(min(u,v)>U and kind==1, ("old support",N,n,u,v))
            outputs.append((kind, u, v, {p:scale*k for p,k in nonzero_terms(coefs).items()}))
            stats["row", balanced, kind] += 1

    actual = Counter({mark(n): 1}) if mark(n) else Counter()
    rest = actual.copy()
    add_to(rest, small, -1)
    test = rest.copy()
    add_to(test, large, -1)
    add_to(test, extra, -1)
    require(not nonzero_terms(test), ("Vaughan", N,n,U,D,test))
    stats["legs"] += 1
    stats["prime powers"] += bool(mark(n) and mark(n)!=n)
    return nonzero_terms(rest), outputs


def outer(counter, left, right):
    for p,c in left.items():
        for q,d in right.items():
            counter[p,q] += c*d


def check_vaughan():
    stats = Counter()
    for N in [100, 126, 216, 300, 450, 728, 1000, 1728, 2100, 4094, 4096, 8000, 10002]:
        for balanced in (False, True):
            # The small Y tests use an integer cutoff. The identity holds for any U.
            U = root(N,3) if balanced else max(1, root(N,4)-1)
            D = root(N**49,100) if balanced else U*U
            require(U <= D and U < N//3, ("parameters", N,U,D))
            rows = {n:one_leg(N,n,U,D,balanced,stats)
                    for n in range((N+2)//3,2*N//3+1)}
            direct, boxes = Counter(), {}
            for n, (left, outs) in rows.items():
                if gcd(n,N)!=1:
                    continue
                right, others = rows[N-n]
                outer(direct,left,right)
                for i,u,v,a in outs:
                    for j,s,t,b in others:
                        require(u*v+s*t==N and gcd(u*v*s*t,N)==1, ("det",N,u,v,s,t))
                        key = (i, j, *( (x-1).bit_length()-1 for x in (u,v,s,t) ))
                        outer(boxes.setdefault(key,Counter()), a,b)
                        stats["four-variable terms"] += 1
            collected = Counter()
            for c in boxes.values():
                add_to(collected,c)
            require(nonzero_terms(direct)==nonzero_terms(collected), ("dyadic", N,U,D))
            stats["boxes"] += len(boxes)
    require(stats["row",True,2]>0 and stats["prime powers"]>0, stats)
    print("Vaughan and determinant PASS", dict(stats))


def character_example():
    count = 0
    for p in (5003, 10007, 20011, 50021, 65537):
        require(factors(p)==(p,), p)
        N = 2*p
        squares = {i*i%p for i in range(1,p)}
        def chi(x):
            return 1 if x%p in squares else -1
        short = [u for u in range(1, isqrt(N)//3+1, 2) if (4*u)**2>=N]
        for u in short:
            for s in short:
                if gcd(u,s)!=1:
                    continue
                admissible = [v for v in range(1, 3*isqrt(N)+4, 2)
                              if N<=3*u*v<=2*N and (N-u*v)%s==0]
                require(admissible, ("no solution",N,u,s))
                for v in admissible:
                    t = (N-u*v)//s
                    require(all(N<=x*x and 9*x*x<=64*N for x in (v,t)), ("long",N,v,t))
                    require(gcd(u*v*s*t,N)==1 and chi(u)*chi(v)*chi(s)*chi(t)==chi(-1),
                            ("character",N,u,v,s,t))
                    count += 1
    print("unit character products PASS", count)


if __name__ == "__main__":
    check_vaughan()
    character_example()
