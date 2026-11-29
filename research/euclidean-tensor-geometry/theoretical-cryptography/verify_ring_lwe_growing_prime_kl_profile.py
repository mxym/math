#!/usr/bin/env python3
"""Finite synthetic checks for the CRT-sector and completion entropy arguments."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import log
from random import Random

import mpmath as mp

rng=Random(9106642)


def dotcase(Q,g,L):
    Z=list(product(range(Q),repeat=L*g))
    # Each slot is a length-L tuple, so no finite-field factorization is used.
    U=list(product(range(Q),repeat=L))
    O=(0,)*L
    D=[v for v in U if v!=O]
    shift=lambda x,v:tuple((a+b)%Q for a,b in zip(x,v))
    w={z:rng.randrange(1,25) for z in Z}
    den=sum(w.values())
    size=Q**((L-1)*g)
    c=F((Q-1)*Q**(L-1),Q**L-1)
    count=0
    for _ in range(min(30,len(Z))):
        x=rng.choice(Z)
        for B in range(1<<g):
            punct=[i for i in range(g) if not (B>>i)&1]
            s=len(punct)
            if not s:
                continue
            holes=set(punct)
            def fill(ds):
                v=iter(ds)
                return sum((next(v) if i in holes else O for i in range(g)),())
            whole=sum(w[shift(x,fill(ds))] for ds in product(U,repeat=s))
            allowed=sum(w[shift(x,fill(ds))] for ds in product(D,repeat=s))
            factor=F((Q-1)**s*size,(Q**L-1)**s*den)
            assert factor*allowed<=factor*(whole-w[x])
            ep=F(size*w[x],den)
            pro=F(Q**((L-1)*(g-s))*whole,den)
            assert factor*whole==c**s*pro
            assert factor*(whole-w[x])==c**s*ep*F(1,Q**((L-1)*s))*F(whole-w[x],w[x])
            # Independent enumeration over the v's with this support and
            # the public rows on active slots gives exactly the same factor.
            if s<=2:
                raw=0
                for v in product(range(1,Q),repeat=s):
                    for A in product(D,repeat=s):
                        ds=tuple(tuple(a*b%Q for b in ar) for a,ar in zip(v,A))
                        raw+=w[shift(x,fill(ds))]
                assert raw==(Q-1)**s*allowed
            count+=1
    return count


def completion():
    count=0
    for Q,g,L in [(2,2,2),(3,2,2),(5,1,2),(2,2,3)]:
        Z=list(product(range(Q),repeat=g*L))
        U=list(product(range(Q),repeat=L))
        O=(0,)*L
        D=[v for v in U if v!=O]
        S=list(product(range(Q),repeat=g))
        shift=lambda x,v:tuple((a+b)%Q for a,b in zip(x,v))
        for _ in range(15):
            d=rng.randrange(1,g+1)
            A=[O if i<d else rng.choice(D) for i in range(g)]
            Ap=[rng.choice(D) if i<d else A[i] for i in range(g)]
            cword=lambda B,s:sum((tuple(v*b%Q for b in a) for a,v in zip(B,s)),())
            C={cword(A,s) for s in S}; Cp={cword(Ap,s) for s in S}
            T={cword(Ap,s) for s in S if all(s[i]==0 for i in range(d,g))}
            assert C<Cp and len(Cp)//len(C)==len(T)==Q**d
            assert {shift(x,y) for x in C for y in T}==Cp
            w={z:rng.randrange(1,100) for z in Z}
            den=sum(w.values())
            def mix(K,z):
                return F(sum(w[shift(z,v)] for v in K),den*len(K))
            p=[mix(C,z) for z in Z]; pp=[mix(Cp,z) for z in Z]
            assert pp==[sum(mix(C,shift(z,v)) for v in T)/len(T) for z in Z]
            kl=lambda vs:sum(float(a)*log(len(Z)*float(a)) for a in vs)
            diff=kl(p)-kl(pp)
            assert -1e-13<=diff<=d*log(Q)+1e-13
            count+=1
    return count


def gamma():
    mp.mp.dps=45
    count=0
    for k in (1,2,3,5,7,18,51):
        for a in (.05,.25,1,3,9,25,51,70):
            b=mp.mpf(a)
            P=lambda j:1-mp.exp(-b)*sum(b**i/mp.factorial(i) for i in range(j))
            val=b*P(k)-k*P(k+1)
            direct=mp.quad(lambda x:(b-x)*mp.exp(-x)*x**(k-1)/mp.factorial(k-1),
                           [0,b])
            assert abs(val-direct)<mp.mpf("1e-39")
            count+=1
    return count


if __name__=="__main__":
    ns=sum(dotcase(*case) for case in [(2,3,2),(3,2,2),(5,2,2),(2,2,3)])
    print(f"PASS sectors={ns}, completions={completion()}, gamma stop-loss={gamma()}")
