#!/usr/bin/env python3
"""Generated finite ring identities and numerical cross-checks of scalar Gaussian phases."""
from cmath import exp as cexp
from fractions import Fraction as F
from itertools import product
from math import exp, pi, log
from random import Random


def words(q, n):
    return list(product(range(q), repeat=n))


def prod(x, y, q):
    n = len(x)
    z = [0] * n
    for i, a in enumerate(x):
        for j, b in enumerate(y):
            if i + j < n:
                z[i + j] += a*b
            else:
                z[i + j - n] -= a*b
    return tuple(a % q for a in z)


def bar(x, q):
    return x[:1] + tuple(-a % q for a in x[:0:-1])


def exact_binary():
    identities = 0
    for n in (1, 2, 4):
        R = words(2, n)
        zero = R[0]
        M = {(u, v): prod(u, v, 2) for u in R for v in R}
        if n == 1:
            x1 = zero
        else:
            x1 = (1, 1) + (0,)*(n-2)
        h = (1,) + (0,)*(n-1)
        J = []
        for r in range(n+1):
            J.append({M[h,v] for v in R})
            h = M[h,x1]
        assert [len(x) for x in J] == [2**(n-r) for r in range(n+1)]
        for r in range(n+1):
            for s in (F(1, 9), F(1, 3), F(4, 5)):
                b = (1-s)/(1+s)
                p0 = (1+s)/2
                p = sum(p0**n * b**sum(u) for u in J[r])
                assert 2**r*p == sum(s**sum(u) for u in J[n-r])
                if r:
                    D = 1 << (r-1).bit_length()
                    assert sum(s**sum(u) for u in J[n-r]) <= (1+s**(n//D))**r
                identities += 1
        for ell in ((2,3) if n < 4 else (2,)):
            for beta in (F(1,4), F(3,5)):
                weights = {v: beta**sum(v) for v in R}
                mean = F(0)
                sizes = []
                for A in product(R, repeat=ell):
                    ker = sum(all(M[a,s] == zero for a in A) for s in R)
                    sizes.append(ker)
                    dual = F(0)
                    for V in product(R, repeat=ell):
                        pair = [M[bar(a,2),v] for a,v in zip(A,V)]
                        if all(sum(c) % 2 == 0 for c in zip(*pair)):
                            dual += beta**sum(sum(v) for v in V)
                    center = sum((1-beta)**sum(sum(M[a,s]) for a in A)
                                 * (1+beta)**(ell*n-sum(sum(M[a,s]) for a in A))
                                 for s in R)/len(R)
                    assert center == dual
                    mean += dual-1
                    identities += 1
                for r in range(n+1):
                    assert F(sum(k >= 2**r for k in sizes), len(sizes)) == F(1,2**(r*ell))
                U = (1+beta)**(n*ell)/2**n
                rhs = U-F(1,2**n)
                for r in range(1,n):
                    rhs += (sum(weights[v] for v in J[r])**ell-1)/2**(n+1-r)
                assert rhs == mean / len(sizes)
    return identities


def exact_odd():
    cases, pivots = 0, 0
    for q,n in ((3,1),(3,2),(5,2),(9,1),(9,2),(15,1),(21,1)):
        R = words(q,n)
        zero = R[0]
        M = {(u,v): prod(u,v,q) for u in R for v in R}
        principal = {v: frozenset(M[u,v] for u in R) for v in R}
        ideals = set(principal.values())
        for r in R:
            for s in R:
                I = {tuple((x+y)%q for x,y in zip(u,v)) for u in principal[r] for v in principal[s]}
                # The multiplication image has equal fibers; test it independently
                # for reachable small ideals, and sample larger fibers.
                if len(R) <= 25 or (sum(r)+2*sum(s)) % 23 == 0:
                    outputs = {}
                    for a,b in product(R, repeat=2):
                        point = tuple((x+y)%q for x,y in zip(M[bar(a,q),r],M[bar(b,q),s]))
                        outputs[point] = outputs.get(point,0)+1
                    assert outputs.keys() == I
                    assert set(outputs.values()) == {len(R)**2//len(I)}
                    cases += 1
        for J in ideals:
            if len(J) in (1,len(R)):
                continue
            G = J
            ds = []
            for j in range(n):
                nextG = {x[:j]+((x[j]+a)%q,)+x[j+1:] for x in G for a in range(q)}
                d = len(nextG)//len(G)
                assert q%d == 0
                ds.append(d)
                G = nextG
            assert len(G) == len(R)
            for t in (.45,.8,1.3,2.):
                ww = [sum(exp(-t*k*k) for k in range(-100,101) if k%q == j)
                      for j in range(q)]
                theta = sum(ww)
                p = sum(__import__('math').prod(ww[j]/theta for j in v) for v in J)
                upper1 = __import__('math').prod(sum(ww[j] for j in range(q) if j%d==0)/theta for d in ds)
                upper2 = (ww[0]/theta)**(log(len(R)/len(J))/log(q))
                assert p <= upper1 + 3e-14 and upper1 <= upper2 + 3e-14
                assert p < upper2 - 1e-12
                pivots += 1
    return cases,pivots


def modulus(a,h,omega):
    w = [exp(-a*(j-h)**2) for j in range(-100,101)]
    return abs(sum(v*cexp(1j*omega*(i-100)) for i,v in enumerate(w)))/sum(w)


def Gaussian_checks():
    from math import prod as mp
    R = Random(64299)
    calls = 0
    for a in (.03,.1,.3,1.,2.,4.,10.):
        for j in range(1,25):
            w = pi*j/12
            top = modulus(a,0,w)
            for h in (.03,.11,.19,.32,.5,.73,-.234):
                assert modulus(a,h,w) <= top + 2e-13
                calls += 1
    phases = 0
    for q in (2,3,4,5,9):
        for a in (.15,.4,.9,2.):
            for _ in range(8):
                v = [R.randrange(q) for _ in range(3)]
                C = sorted({tuple(j*x%q for x in v) for j in range(q)})
                def chart(u):
                    mass = [sum(exp(-a*(k+u)**2) for k in range(-100,101) if k%q==j)
                            for j in range(q)]
                    Z = sum(mass)
                    return [q*m/Z for m in mass]
                v0 = chart(0)
                origin = sum(mp(v0[-x%q] for x in w) for w in C)/len(C)-1
                p0_hat = [sum(v0[x]*cexp(2j*pi*x*k/q) for x in range(q))/q for k in range(q)]
                fourier = sum(mp(p0_hat[k] for k in s)
                              for s in product(range(q),repeat=3)
                              if sum(x*y for x,y in zip(s,v))%q==0)-1
                assert abs(origin-fourier) < 1e-11
                for _ in range(15):
                    u = [R.random() for i in range(3)]
                    j = [R.randrange(q) for i in range(3)]
                    L = [chart(x) for x in u]
                    ratio = sum(mp(L[i][(j[i]-w[i])%q] for i in range(3)) for w in C)/len(C)
                    assert abs(ratio-1) <= origin+1e-11
                    phases += 1
    return calls, phases


print('PASS exact binary centered/rank/mean identities:', exact_binary())
print('PASS exact odd ring fibers and numerical strict ideal gaps:', *exact_odd())
print('PASS scalar characteristic and subgroup phase supremum sanity:', *Gaussian_checks())
