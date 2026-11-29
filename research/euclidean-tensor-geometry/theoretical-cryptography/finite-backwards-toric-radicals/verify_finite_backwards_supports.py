#!/usr/bin/env python3
"""Exact controls for support-difference classification and origin cones."""
from itertools import combinations, product
from math import gcd
from fractions import Fraction as F

def mul(A,B):
    return tuple(tuple(sum(a*b for a,b in zip(r,c)) for c in zip(*B)) for r in A)

def power(A,n):
    R=((1,0),(0,1))
    while n:
        if n&1: R=mul(R,A)
        A=mul(A,A)
        n//=2
    return R

def send(A,v):
    return tuple(sum(a*b for a,b in zip(r,v)) for r in A)

def canonical(S):
    a,b=min(S)
    return {(x-a,y-b) for x,y in S}

def pure_power(x,p):
    if x<=1: return False
    while x%p==0: x//=p
    return x==1

def finite_support_direct(A,S,p):
    old=canonical(S)
    new=canonical(set(send(A,v) for v in S))
    for i in (0,1):
        w=max(u[i] for u in old)-min(u[i] for u in old)
        if w:
            v=max(u[i] for u in new)-min(u[i] for u in new)
            q,r=divmod(v,w)
            if r or not pure_power(q,p): return False
            return {(q*x,q*y) for x,y in old}==new
    raise AssertionError("singleton support not in test")

def cone_rank(A,q):
    C=((A[0][0]-q,A[0][1]),(A[1][0],A[1][1]-q))
    rows=[r for r in C if r!=(0,0)]
    if not rows: return 2,True
    a,b=rows[0]
    if any(a*y-b*x for x,y in rows): return 0,False
    v=(b,-a)
    return 1,min(v)>=0 or max(v)<=0

panels=[]
for a,d,c in product(range(2,7),range(2,7),range(4)):
    panels.append((((a,0),(c,d)),(a**24,d**24)))
for a,c in product(range(2,9),range(1,7)):
    if abs(a-c)>1:
        panels.append((((a,c),(c,a)),((a+c)**24,(a-c)**24)))
for a,d in product(range(2,9),repeat=2):
    panels.append((((0,d),(a,0)),((a*d)**12,)))
# Rational conjugate block with both archimedean moduli >1 and unequal.
panels.append((((3,1),(2,3)),()))

pts=((-1,0),(0,0),(1,0),(0,1),(1,-1),(2,0),(1,1),(0,2))
supports=[s for k in (2,3,4) for s in combinations(pts,k)]
support_checks=periodic=cone_checks=origin_obstructions=defective=0
for B,alphas in panels:
    A=power(B,24)
    for p in (2,3,5,7):
        qs=sorted({x for x in alphas if pure_power(x,p)})
        for S in supports:
            delta=canonical(S)
            result=any(all(send(A,v)==(q*v[0],q*v[1]) for v in delta) for q in qs)
            assert finite_support_direct(A,S,p)==result
            support_checks+=1
            periodic+=result
        for q in qs:
            r,positive=cone_rank(A,q)
            # In dimension two an actual rational nonnegative axis or
            # one-dimensional primitive kernel vector gives the full check.
            C=((A[0][0]-q,A[0][1]),(A[1][0],A[1][1]-q))
            found=any(all(z==0 for z in send(C,(x,y))) for x,y in ((1,0),(0,1)))
            for a,b in C:
                if a*b<0:
                    g=gcd(a,b)
                    v=(abs(b)//g,abs(a)//g)
                    found=found or send(C,v)==(0,0)
            assert found==positive
            cone_checks+=1
            origin_obstructions+=not positive
            defective+=(len(alphas)==2 and alphas[0]==alphas[1] and r==1)
assert origin_obstructions and defective
print("Finite support tests / exactly finite shapes:",support_checks,periodic)
print("Rational origin cone tests / excluded / defective slopes:",cone_checks,origin_obstructions,defective)
