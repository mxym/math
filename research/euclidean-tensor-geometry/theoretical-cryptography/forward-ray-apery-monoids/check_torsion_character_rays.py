#!/usr/bin/env python3
"""Finite torsion characters and rank-one half-orbit stabilizers."""
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm,prod
from random import Random

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def support(m):return list(product(*(range(q) for q in m)))
def evaluate(c,x,m):return sum(F(k*a,q) for k,a,q in zip(c,x,m))%1
def primitive(c):
    k=gcd(*c)
    return tuple(a//k for a in c) if k else c
def finite_closure(S,rel,F0):
    return {g for g in F0 if all(r[g] in {r[h] for h in S} for r in rel)}
def fibres(F0,rows,m,q,mark):
    table=[]
    for c in rows:
        K={f:evaluate(c,f,m) for f in F0}
        t=K[mark]; order=len(set(K.values()))
        assert order==lcm(*(r.denominator for r in K.values()))
        # All arithmetic is done in the cyclic image, preserving its exact size.
        K={x:int(v*order) for x,v in K.items()}; t=int(t*order)
        table.append((K,order,t))
    return table
def ray_table(S,units,q,F0,records):
    more=[]
    for K,m,t in records:
        makers=[{K[a] for a in units},{K[a] for a in S},set(range(m))]
        A={}
        for n in range(2+q):
            r=n%q; k=n//q
            for a in makers[min(n,2)]:
                z=(r,(a-k*t)%m)
                A[z]=min(k,A.get(z,k))
        assert len(A)==q*m and A[(0,0)]==0
        more.append(A)
    return more
def test_monoid(S,units,q,mark,F0,records):
    A=ray_table(S,units,q,F0,records)
    S0=finite_closure(units,[x[0] for x in records],F0)
    S1=finite_closure(S,[x[0] for x in records],F0)
    count=yes=0
    def check(n,f):
        for (K,m,t),C in zip(records,A):
            z=K[f]
            for (r,b),k in C.items():
                j,s=divmod(r+k*q+n,q)
                a2=(b+k*t+z-j*t)%m
                if j<C[(s,a2)]: return False
        return True
    for n,a in product(range(-2,7),F0):
        val=check(n,a)
        assert val==(n>=2 or n==1 and a in S1 or n==0 and a in S0)
        count+=1;yes+=val
    return count,yes,sum(map(len,A)),S1

def main():
    rng=Random(837); panels=closed=fail=tests=passes=phases=0
    for m in ((2,),(4,),(2,2),(2,4),(3,3)):
        T=support(m)
        full=[{f:evaluate(c,f,m) for f in T} for c in T]
        P=sorted({primitive(c) for c in T if any(c)})
        assert all(gcd(*z)==1 for z in P)
        P+=[tuple(int(i==j) for i in range(len(m))) for j in range(len(m))]
        P+=[(1,)*len(m)]
        rel=[{f:evaluate(c,f,m) for f in T} for c in P]
        q=rng.randrange(2,5); mark=rng.choice(T)
        data=fibres(T,P,m,q,mark)
        for mask in range(1<<len(T)):
            S={a for i,a in enumerate(T) if mask>>i&1}; units={T[0]}
            f=finite_closure(S,full,T); e=finite_closure(S,rel,T)
            assert f==e
            if len(m)==1: assert f==S
            if len(m)==2 and len(S)==len(T)-1:
                assert f==set(T) and f!=S
            a,b,c,v=test_monoid(S,units,q,mark,T,data)
            assert v==f
            panels+=1;closed+=f==S;fail+=f!=S;tests+=a;passes+=b;phases+=c
    print(f"torsion panels/closed/obstructions/ray tests/allowed/Apéry phases={panels}/{closed}/{fail}/{tests}/{passes}/{phases}")
    # A full orbit test ignoring individual half-ray starts is insufficient:
    # independent forward shifts see a nonnegative orthant, not its lattice.
    final=0
    for q,r in product(range(1,5),range(1,5)):
        def p(k,t):return k>=0 and t>=0 and k%q==0 and t%r==0
        for k,t in product(range(-6,9),repeat=2):
            lattice=k%q==0 and t%r==0
            assert not p(k,t) or lattice
            if lattice and not p(k,t):final+=1
    print(f"negative component shifts rejected={final}")
if __name__=="__main__":main()
