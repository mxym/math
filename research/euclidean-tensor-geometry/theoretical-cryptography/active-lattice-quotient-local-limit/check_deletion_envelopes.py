#!/usr/bin/env python3
"""Direct pair-covariance, residue-frequency and deletion-envelope checks."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import comb,prod
from random import Random

def det(x,y): return x[0]*y[1]-x[1]*y[0]
def activity(rows):
    A=defaultdict(F)
    for v,p in rows:A[v]+=p*(1-p)
    return A
def cov(A):
    return [[sum(a*v[i]*v[j] for v,a in A.items()) for j in range(2)]
            for i in range(2)]
def detcov(G):return G[0][0]*G[1][1]-G[0][1]*G[1][0]
def pmf(rows):
    P={(0,0):F(1)}
    for (u,v),p in rows:
        Q=defaultdict(F)
        for (x,y),a in P.items():
            Q[x,y]+=a*(1-p)
            Q[x+u,y+v]+=a*p
        P=Q
    return P

rng=Random(2029)
panels=removals=chars=0
for case in range(40):
    dirs=[(2,0),(0,2),(1,0),(0,1),(1,1),(1,-1)]
    r=[((2,0),F(1,3)),((0,2),F(2,5))]
    r += [(rng.choice(dirs),F(1,rng.randrange(2,8))) for _ in range(7+case%4)]
    A=activity(r); G=detcov(cov(A))
    assert G==sum(A[v]*A[w]*det(v,w)**2 for v,w in combinations(A,2))
    assert G>0
    pair=max((A[v]*A[w],v,w) for v,w in combinations(A,2) if det(v,w))
    for k in (0,1,3,len(r)//2,len(r)):
        dropped=set(rng.sample(range(len(r)),k))
        r1=[(v,p) for i,(v,p) in enumerate(r) if i not in dropped]
        A1=activity(r1)
        for v in pair[1:]:
            assert A[v]-k*F(1,4)<=A1[v]<=A[v]
            assert 1+A[v]<=(1+k)*(1+A1[v])
        P=pmf(r1)
        assert sum(P.values())==1
        assert max(P.values())**2*G <= 16*(1+k)**2
        for h in ((0,1),(1,0),(1,1)):
            val=sum(p*(-1 if (h[0]*x[0]+h[1]*x[1])%2 else 1) for x,p in P.items())
            odd=[p for v,p in r1 if (v[0]*h[0]+v[1]*h[1])%2]
            assert val**2==prod(1-4*p*(1-p) for p in odd)
            chars+=1
        removals+=1
    panels+=1

peaks=0
for m,n in ((10000,100),(16384,64),(12288,48),(10000,40)):
    # Two fair binomial coordinates; actual lattice has spacing two in both.
    p=F(comb(m,m//2),2**m)*F(comb(n,n//2),2**n)
    covariance=F(m*n,16)  # determinant in lattice coordinates, not ambient ones
    assert F(1,41)<covariance*p*p<F(1,39)
    peaks+=1
print("activity panels / deletion panels / exact residue characters / anisotropic peaks:",
      panels,removals,chars,peaks)
