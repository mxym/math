#!/usr/bin/env python3
"""Verify rational box witnesses by independent vertex feasibility."""
from fractions import Fraction as F
from itertools import combinations, product
from math import ceil, floor, lcm, gcd
from random import Random


def rref(rows, n):
    a = [list(map(F,row)) for row in rows]
    p = []
    for j in range(n):
        k = len(p)
        i = next((i for i in range(k,len(a)) if a[i][j]),None)
        if i is None:
            continue
        a[i],a[k] = a[k],a[i]
        div = a[k][j]
        a[k] = [v/div for v in a[k]]
        for i,row in enumerate(a):
            if i!=k and row[j]:
                a[i] = [u-row[j]*v for u,v in zip(row,a[k])]
        p.append(j)
    return a,p


def solve(A,b,n):
    a,p = rref([list(row)+[v] for row,v in zip(A,b)],n)
    if any(row[-1] for row in a[len(p):]):
        return None
    x = [F(0)]*n
    for i,j in enumerate(p):
        x[j] = a[i][-1]
    return x


def kernel(rows,n):
    a,p = rref(rows,n)
    for j in range(n):
        if j not in p:
            v = [F(0)]*n
            v[j] = F(1)
            for i,k in enumerate(p):
                v[k] = -a[i][j]
            yield v


def dot(a,b):
    return sum((u*v for u,v in zip(a,b)),F(0))


def times(a,opts):
    return [dot(a,row) for row in opts]


def primitive(v):
    d = lcm(*(x.denominator for x in v))
    z = [int(x*d) for x in v]
    g = gcd(*z)
    return tuple(x//g for x in z)


def coco(A,K,n):
    out = []
    for k in range(1,n+1):
        for S in combinations(range(n),k):
            if any(set(T).issubset(S) for T,y in out):
                continue
            y = next(kernel([[v[i] for i in S] for v in K],k),None)
            if y is not None:
                assert all(y)
                p = primitive(y)
                z = tuple(p[S.index(i)] if i in S else 0 for i in range(n))
                out.append((S,z))
    return [z for S,y in out for z in (y,tuple(-v for v in y))]


def egcd(a,b):
    if not b:
        return a,1,0
    d,x,y = egcd(b,a%b)
    return d,y,x-(a//b)*y


def bezout(c):
    z,g = [],0
    for b in c:
        g,s,t = egcd(g,b)
        z = [s*v for v in z]+[t]
    assert g==1 and dot(c,z)==1
    return z


def feasible(A,x,r,a,b):
    n = len(x)
    l,u = [ceil(v-r*w) for v,w in zip(x,a)],[floor(v+r*w) for v,w in zip(x,b)]
    if any(i>j for i,j in zip(l,u)):
        return False
    rank = len(rref(A,n)[1])
    for S in combinations(range(n),rank):
        C = [[w[j] for j in S] for w in A]
        if len(rref(C,rank)[1])!=rank:
            continue
        T = [j for j in range(n) if j not in S]
        for vals in product(*[sorted({l[j],u[j]}) for j in T]):
            r0 = [-sum(row[j]*z for j,z in zip(T,vals)) for row in A]
            sol = solve(C,r0,rank)
            if sol is not None and all(l[j]<=z<=u[j] for j,z in zip(S,sol)):
                return True
    return False


def test(A,n,a,b,rng):
    K = list(kernel(A,n))
    active = [j for j in range(n) if any(z[j] for z in K)]
    H = coco(A,K,n)
    base = {i:1/(a[i]+b[i]) for i in active}
    heq = {y:F(sum(map(abs,y))-1)/sum(abs(v)*(a[i] if v>0 else b[i])
                                    for i,v in enumerate(y) if v)
           for y in H}
    R = max([F(0),*base.values(),*heq.values()])
    checks = 0
    for j in range(12):
        t = [F(rng.randrange(-11,12),rng.randrange(1,8)) for z in K]
        x = times(t,list(zip(*K))) if K else [F(0)]*n
        assert feasible(A,x,R,a,b)
        checks += 1
    lower=0
    for y,r in heq.items():
        if r==0:
            continue
        S = [i for i in range(n) if y[i]]
        C = [abs(y[i]) for i in S]
        k = bezout(C)
        t = [(1 if y[i]>0 else -1)*(k0-1+r*(a[i] if y[i]>0 else b[i])) for i,k0 in zip(S,k)]
        restriction = [[z[i] for z in K] for i in S]
        u = solve(restriction,t,len(K))
        assert u is not None
        x = times(u,list(zip(*K)))
        assert all(not dot(v,x) for v in A)
        assert not feasible(A,x,r*F(39,40),a,b)
        assert feasible(A,x,R,a,b)
        lower += 1
    for i,r in base.items():
        t = r*F(39,40)
        j = next(j for j,z in enumerate(K) if z[i])
        want = (1+t*(a[i]-b[i]))/2
        x = [z*want/K[j][i] for z in K[j]]
        assert not feasible(A,x,t,a,b)
        lower += 1
    return checks,lower,R


def main():
    rng=Random(1718)
    configs=[([[3,-1]],2), ([[1,1,1,1]],4), ([[1,0,0],[0,0,1]],3),
             ([],4), ([[1,0],[0,1]],2), ([[1,0,1,0],[0,1,1,1]],4)]
    for n in range(2,6):
        for rep in range(8):
            configs.append(([[rng.randrange(-2,3) for _ in range(n)]
                             for j in range(rng.randrange(1,n+1))],n))
    upper=lower=0
    for A,n in configs:
        for phase in range(2):
            a = [F(1) if phase==0 else F(rng.randrange(1,8),rng.randrange(1,7)) for _ in range(n)]
            b = [F(1) if phase==0 else F(rng.randrange(1,8),rng.randrange(1,7)) for _ in range(n)]
            u,l,r = test(A,n,a,b,rng)
            if A==[[3,-1]] and phase==0:
                assert r==F(3,4) and F(3,2)>r
            upper+=u
            lower+=l
    print('{} rational subspace-width panels; {} feasible vertex probes; {} sharp failures PASS'
          .format(2*len(configs),upper,lower))


if __name__=='__main__':
    main()
