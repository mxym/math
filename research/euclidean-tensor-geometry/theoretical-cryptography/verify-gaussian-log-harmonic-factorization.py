#!/usr/bin/env python3
"""Generated finite diagnostics for log-Fourier block factorization; no input."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import cos, log, pi
from random import Random

rng = Random(349109)


def addto(dst, src, c=1):
    for x,v in src.items():
        dst[x] += c*v


def S(x, mod):
    out = defaultdict(F)
    out[x] += F(1,2)
    out[tuple(-a % q for a,q in zip(x,mod))] += F(1,2)
    out[(0,)*len(x)] -= 1
    return out


def proj(x,j):
    return tuple(a if i==j else 0 for i,a in enumerate(x))


def K(x, mod):
    ans = S(x,mod)
    for j in range(len(x)):
        addto(ans,S(proj(x,j),mod),-1)
    return ans


def scale(x,n,mod):
    return tuple(n*a % q for a,q in zip(x,mod))


def norm(m):
    return sum(abs(v) for v in m.values())


def signed(m):
    return sum(v*(-1 if sum(bool(a) for a in x)==1 else 1) for x,v in m.items())


def coef(q,n):
    return 2*q**n / (n*(1-q**(2*n)))


def tail(q,N):
    return 2*q**(N+1)/((N+1)*(1-q**(2*N+2))*(1-q))


def defect_exact():
    n = 0
    for mod in ((2,2),(2,3,4),(3,3),(4,6,2)):
        for x in product(*map(range,mod)):
            k = sum(bool(a) for a in x)
            assert signed(K(x,mod))==norm(K(x,mod))==(2*k if k>=2 else 0)
            for d in range(1,13):
                M = defaultdict(F)
                for z,v in K(x,mod).items():
                    M[scale(z,d,mod)] += v
                assert M==K(scale(x,d,mod),mod)
                assert norm(K(scale(x,2*d,mod),mod))<=norm(M)
                n += 1
    return n


def signed_log_exact():
    n = 0
    qset = (F(1,4),F(1,2),F(2,3),F(3,4))
    for mod in ((4,6),(2,3,5),(3,3,3),(5,7)):
        G = list(product(*map(range,mod)))
        for _ in range(20):
            inputs = [(rng.choice(G),rng.choice(qset)) for _ in range(4)]
            D,L1,budget = defaultdict(F),F(0),F(0)
            for x,q in inputs:
                k=norm(K(x,mod))
                L1 += coef(q,1)*k
                budget += tail(q,32)*k
                for l in range(1,33):
                    addto(D,K(scale(x,l,mod),mod),(-1)**(l+1)*coef(q,l))
                    assert coef(q,l)<=coef(q,1)/l**2
                    assert coef(q,2*l)<coef(q,l)/4
            if L1>0:
                assert signed(D)-budget>=F(2,3)*L1
                # Rational, weaker diagnostic than the proved pi^2/6 constant.
                assert norm(D)+budget <= F(5,3)*L1
            else:
                assert norm(D)==0
            n += 1
    return n


def direct_gauss_diagnostic():
    n = 0
    for mod in ((2,4),(3,5),(2,3,4)):
        G = list(product(*map(range,mod)))
        for i in range(30):
            A = [(rng.choice(G),rng.choice((F(1,4),F(1,2),F(3,5)))) for _ in range(3)]
            B = [(scale(x,(-1)**i,mod),q) for x,q in A]+[((0,)*len(mod),F(2,3))]
            for w in G:
                def direct(X):
                    ans = 0
                    for x,q in X:
                        z = sum(F(a*b,r) for a,b,r in zip(x,w,mod))
                        terms = [float(q**(j*j)) for j in range(1,16)]
                        ans += log((1+2*sum(k*cos(2*pi*j*float(z))
                                             for j,k in enumerate(terms,1)))
                                   /(1+2*sum(terms)))
                    return ans
                measured = direct(A)
                assert abs(measured-direct(list(reversed(B))))<1e-11
                predicted = 0
                for x,q in A:
                    z = sum(F(a*b,r) for a,b,r in zip(x,w,mod))
                    predicted += sum((-1)**(l+1)*float(coef(q,l))*(cos(2*pi*l*float(z))-1)
                                     for l in range(1,72))
                assert abs(predicted-measured)<1e-11
                n += 1
    return n


def gadget_cut_exact():
    count = 0
    for m in (3,4):
        V = list(product((0,1),repeat=m))
        edges = [tuple(j for j,x in enumerate(mask) if x) for mask in V if sum(mask)>=2]
        for A,B in product(edges,repeat=2):
            H = (A,B)
            arcs = []
            for i,edge in enumerate(H):
                u,v = m+2*i,m+2*i+1
                arcs += [(u,v,F(i+1,2))]
                for j in edge:
                    arcs.extend([(j,u,F(4)),(v,j,F(4))])
            for shore in V[1:-1]:
                cost = min(sum(w for i,j,w in arcs if X[i]==1 and X[j]==0)
                           for X in (shore+aux for aux in product((0,1),repeat=4)))
                assert cost == sum(F(i+1,2) for i,edge in enumerate(H)
                                   if len({shore[j] for j in edge})>1)
                count += 1
    return count


if __name__=="__main__":
    print("PASS exact signed-defect, torsion and dilation rows:",defect_exact())
    print("PASS exact rational heterogeneous harmonic checks:",signed_log_exact())
    print("PASS scalar pmf versus log formula (numeric diagnostics):",direct_gauss_diagnostic())
    print("PASS exact rational hypergraph-cut gadget rows:",gadget_cut_exact())
