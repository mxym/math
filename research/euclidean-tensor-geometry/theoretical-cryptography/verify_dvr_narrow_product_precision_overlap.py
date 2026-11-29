#!/usr/bin/env python3
"""Exact finite Smith chains, rank-one overlap and entrance eigenfunctions."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from functools import lru_cache

def prod(xs):
    p=F(1)
    for x in xs:p*=x
    return p

@lru_cache(None)
def W(q,i):
    return prod(1-F(1,q**j) for j in range(1,i+1))

@lru_cache(None)
def K(q,i,j):
    return F(1,q**(j*j))*W(q,i)**2/(W(q,j)**2*W(q,i-j))

def g(q,b,i):
    if i<b:return F(0)
    return W(q,i)**2*W(q,2*b)/(W(q,b)**2*W(q,i-b)*W(q,i+b))

eigen_count=0
for q in (2,3,4,5,7):
    for i in range(13):
        assert sum(K(q,i,j) for j in range(i+1))==1
        for b in range(1,6):
            assert sum(K(q,i,j)*g(q,b,j) for j in range(i+1))==g(q,b,i)/q**(b*b)
            eigen_count+=1

def chain(q,n,e):
    ans={():F(1)}
    for _ in range(e):
        nxt={}
        for x,m in ans.items():
            i=x[-1] if x else n
            for j in range(i+1):
                nxt[x+(j,)]=m*K(q,i,j)
        ans=nxt
    return ans

def column(ages,e):
    return tuple(sum(x>=j for x in ages) for j in range(1,e+1))

def val(x,q,e):
    if not x:return e
    j=0
    while j<e and x%q==0:
        j+=1
        x//=q
    return j

def sn2(A,q,e):
    z=min(val(x,q,e) for x in A)
    if z==e:return (e,e)
    a,b,c,d=(x//q**z for x in A)
    return z,min(e,z+val(a*d-b*c,q,e-z))

enumerated, orbit_counts=0,0
for e in (1,2,3,4):
    q=2
    M=q**e
    unif=Counter()
    rank1=Counter()
    for a,b,c,d in product(range(M),repeat=4):
        unif[column(sn2((a,b,c,d),q,e),e)]+=1
        A=((a*c)%M,(a*d)%M,(b*c)%M,(b*d)%M)
        rank1[column(sn2(A,q,e),e)]+=1
        enumerated+=1
    assert {x:F(w,M**4) for x,w in unif.items()}==chain(q,2,e)
    # First minimum valuation of two independent entries is capped geometric
    # with q^{-2} ratio; compare resulting rank-one age distribution.
    vals=[F(q*q-1,q**(2*(v+1))) for v in range(e)]+[F(1,q**(2*e))]
    form=Counter()
    for a,b in product(range(e+1),repeat=2):
        form[column((min(e,a+b),e),e)]+=vals[a]*vals[b]
    assert {x:F(w,M**4) for x,w in rank1.items()}==dict(form)
    orbit_counts+=len(unif)+len(rank1)

def add_geom(old,q,j,e):
    P=[F(q**j-1,q**(j*(k+1))) for k in range(e)]+[F(1,q**(j*e))]
    nxt=Counter()
    for u,v in old.items():
        for k,p in enumerate(P):
            nxt[min(e,u+k)]+=v*p
    return nxt

overlap_tests=0
for q in (2,3,5):
    for multiplicity in range(4):  # optional extra rank-1 square factors
        for e in (5,7,10,13,16):
            U=chain(q,2,e)
            val_alt=Counter({0:F(1)})
            # A tall and a wide factor give independent minimum valuations of two entries.
            for rate in [2,2]+[1]*multiplicity:
                val_alt=add_geom(val_alt,q,rate,e)
            P={column((v,e),e):w for v,w in val_alt.items()}
            ov=sum(min(U.get(x,0),p) for x,p in P.items())
            norm=ov*q**e
            assert 0<norm<=g(q,1,2)+F(2,q**(3*e))
            if e==16:
                assert abs(norm-g(q,1,2))<F(1,10_000)
            overlap_tests+=1

# Direct-summand count for rank-one over Z/2^e from primitive vectors.
summand_tests=0
for n,e in product((2,3),(1,2,3)):
    q=2
    M=q**e
    units=range(1,M,2)
    seen=set()
    for x in product(range(M),repeat=n):
        if any(v%2 for v in x):
            seen.add(min(tuple(u*v%M for v in x) for u in units))
    assert len(seen)==q**((e-1)*(n-1))*(q**n-1)//(q-1)
    summand_tests+=1

# Entry-truncation rank chain itself gives the normalized first-hit masses.
hit_tests=0
for q in (2,3,5):
    for n,b in ((4,1),(4,2),(5,3)):
        for e in (5,9,13):
            Z=chain(q,n,e)
            from_chain=sum(p for x,p in Z.items() if x[-1]==b)*q**(e*b*b)
            assert from_chain<=g(q,b,n)
            if e>=9:
                assert abs(from_chain-g(q,b,n))<F(1,100)
            hit_tests+=1
print("PASS eigen / matrices / orbit rows / overlap / summands / hitting:",
      eigen_count, enumerated, orbit_counts, overlap_tests, summand_tests,hit_tests)
