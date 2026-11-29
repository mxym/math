#!/usr/bin/env python3
"""Small exact and high-precision checks for the supplied mixed forward law.
Uses Python 3, SymPy and mpmath. This is not a density evaluator or inference code.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import random

import mpmath as mp
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form

rng=random.Random(5783027)


def residues(q,d):
    return list(product(range(q),repeat=d))


def module(q,G,N):
    if not G:
        return {(0,)*N}
    return {tuple(sum(a*g[j] for a,g in zip(v,G))%q for j in range(N))
            for v in residues(q,len(G))}


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def phase_checks(q,p,h,G):
    N=p+h
    C=module(q,G,N)
    lifts={c[:p]:c[p:] for c in sorted(C)}
    U=sorted(lifts)
    K=sorted(c[p:] for c in C if not any(c[:p]))
    V=[k for k in residues(q,h) if all(dot(k,b)%q==0 for b in K)]
    assert len(K)*len(U)==len(C) and len(K)*len(V)==q**h
    P=hermite_normal_form(sp.Matrix([*U,*[tuple(q*int(i==j) for j in range(p))
                                          for i in range(p)]]).T)
    H=sp.Matrix(h,p,lambda j,i:lifts[tuple(int(x)%q for x in P[:,i])][j])
    B=H*P.inv()
    assert all((q*v).is_Integer for v in B) and abs(P.det())*len(U)==q**p
    vcheck=0
    Pairs=[]
    for a in U:
        ba=B*sp.Matrix(a)
        assert all(z.is_Integer for z in ba)
        assert (a+tuple(int(z)%q for z in ba)) in C
        for k in V:
            exp=q*dot(k,ba)
            assert exp.is_Integer
            for i in range(p):
                # Mod-q invariance of the exponent in q-th roots.
                assert int(q*dot(k,B[:,i]))%q==0
            assert q*(dot(k,lifts[a])-dot(k,ba))%q**2==0
            Pairs.append((a,k,int(exp)))
            vcheck+=1
    weights=[[rng.randint(1,13) for x in range(q)] for j in range(N)]
    def pr(v,offset):
        w=1
        for i,x in enumerate(v,offset):
            w*=weights[i][x]
        return w
    z=sp.Symbol("z")
    rhs=defaultdict(int)
    for a,k,e in Pairs:
        for b in residues(q,h):
            rhs[(q*dot(k,b)-e)%q**2]+=pr(a,0)*pr(b,p)*len(K)
    rhs[0]-=q**h*sum(pr(c,0) for c in C)
    rem=sp.rem(sp.Poly.from_dict({(e,):v for e,v in rhs.items()},z,domain="ZZ"),
               sp.Poly(sp.cyclotomic_poly(q*q,z),z,domain="ZZ"))
    assert rem.is_zero
    return vcheck


def series_mul(f,g,L):
    h=defaultdict(F)
    for i,x in f.items():
        for j,y in g.items():
            if i+j<=L:
                h[i+j]+=x*y
    return {i:x for i,x in h.items() if x}


def series_log(f,L):
    assert f[0]==1
    u={i:x for i,x in f.items() if i and x}
    v={0:F(1)}
    r=defaultdict(F)
    for j in range(1,L+1):
        v=series_mul(v,u,L)
        if not v:
            break
        for i,x in v.items():
            r[i]+=x*F((-1)**(j-1),j)
    return {i:x for i,x in r.items() if x}


def largest(S,adj):
    if not S:
        return set()
    c={min(S)}
    while True:
        d=c|{j for i in c for j in adj[i] if j in S}
        if d==c:
            return c
        c=d


def support_checks():
    N=rng.randint(3,7)
    p=rng.randint(1,N-1)
    B=[[rng.randrange(2) for _ in range(p)] for _ in range(N-p)]
    c0=[tuple(i for i in range(p) if rng.random()<.35) for _ in range(2)]
    c1=[tuple(i for i in range(p,N) if rng.random()<.35) for _ in range(2)]
    adj=[set() for _ in range(N)]
    for i in range(p):
        for j in range(N-p):
            if B[j][i]:
                adj[i].add(j+p);adj[j+p].add(i)
    for c in c0+c1:
        for i in c:
            adj[i].update(j for j in c if j!=i)
    cst=[rng.randint(1,4) for _ in range(N)]
    M=[F(rng.randint(1,5),31+rng.randrange(30)) for _ in range(N)]
    L=rng.randint(3,9)
    def sets(T):
        return [set(j for i,j in enumerate(T) if k>>i&1) for k in range(2**len(T))]
    def pol(S):
        r=defaultdict(F)
        for T in sets(sorted(S)):
            if any(len(T.intersection(c))%2 for c in c0+c1):
                continue
            degree=sum(cst[j] for j in T)
            if degree>L:
                continue
            parity=sum(B[j-p][i] for i in T if i<p for j in T if j>=p)
            x=F((-1)**parity)
            for j in T:
                x*=M[j]
            r[degree]+=x
        return dict(r)
    full=set(range(N))
    tab={frozenset(S):series_log(pol(S),L) for S in sets(sorted(full))}
    total=defaultdict(F)
    num=0
    for W in sets(sorted(full))[1:]:
        a=defaultdict(F)
        for S in sets(sorted(W)):
            for j,x in tab[frozenset(S)].items():
                a[j]+=x*(-1)**(len(W)-len(S))
        a={j:x for j,x in a.items() if x}
        if len(largest(W,adj))!=len(W) or sum(cst[j] for j in W)>L:
            assert not a
            num+=1
        else:
            for j,x in a.items():
                total[j]+=x
    assert {j:x for j,x in total.items() if x}==tab[frozenset(full)]
    return num


def envelopes():
    mp.mp.dps=60
    m=mp.mpf
    cases=0
    for q in range(2,12):
        for w in (24,25,40,61):
            for v in (m("-0.4999"),m("-0.25"),m("-0.11"),m("0"),m("0.25"),m("0.4999")):
                for a in range(1,q):
                    d=min(a,q-a)
                    A=mp.pi**2*w/(1-2*abs(v))
                    rat=(sum(mp.exp(-A*(a+q*j-v)**2) for j in range(-6,7))/
                         sum(mp.exp(-A*(q*j-v)**2) for j in range(-6,7)))
                    assert rat<=4*mp.exp(-w*d*d)
                    phi=v+(m(2)/13)
                    ft=lambda k:sum(mp.exp(-w*(k+q*j)**2+
                                     2j*mp.pi*(k+q*j)*phi) for j in range(-6,7))
                    assert abs(ft(a)/ft(0))<=4*mp.exp(-w*d*d)
                    cases+=2
    return cases


def main():
    nv=0
    for q in range(2,8):
        for a in range(q):
            for b in range(q):
                nv+=phase_checks(q,1,1,[(a,b)])
        for _ in range(15):
            p,h=rng.choice([(1,2),(2,1),(2,2)])
            G=[rng.choices(range(q),k=p+h) for _ in range(rng.randrange(4))]
            nv+=phase_checks(q,p,h,G)
    assert phase_checks(4,1,1,[(2,1)])==4
    assert all(2*k*2%4==0 for k in range(4))  # every integral B fails
    ns=sum(support_checks() for _ in range(90))
    nw=envelopes()
    print(f"PASS exact phases={nv}, cancellation supports={ns}, heat envelopes={nw}")


if __name__=="__main__":
    main()
