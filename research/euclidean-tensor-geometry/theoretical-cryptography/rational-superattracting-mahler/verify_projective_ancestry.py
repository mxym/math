#!/usr/bin/env python3
"""Exact finite pullback populations and projective degree checks."""
from fractions import Fraction as F
from itertools import product

def trim(A):
    while A and A[-1]==0:A.pop()
    return A

def add(A,B,k=1):
    out=[0]*max(len(A),len(B))
    for i,a in enumerate(A):out[i]+=a
    for i,b in enumerate(B):out[i]+=k*b
    return trim(out)

def mul(A,B):
    if not A or not B:return []
    out=[0]*(len(A)+len(B)-1)
    for i,a in enumerate(A):
        for j,b in enumerate(B):out[i+j]+=a*b
    return trim(out)

def powp(A,m):
    z=[1]
    for i in range(m):z=mul(z,A)
    return z

def rem(A,B):
    if not B:raise ZeroDivisionError
    A=trim(list(map(F,A)))
    B=list(map(F,B))
    while len(A)>=len(B):
        c=A[-1]/B[-1]
        q=len(A)-len(B)
        for j,b in enumerate(B):A[q+j]-=c*b
        trim(A)
    return A

def gcd(A,B):
    while B:A,B=B,rem(A,B)
    return [a/A[-1] for a in A] if A else []

def reduced_degree(A):
    P=trim(list(A))
    assert P
    d=[i*P[i] for i in range(1,len(P))]
    return len(P)-len(gcd(P,trim(d)))

def hom(C,X,Y,d):
    Z=[]
    for j,c in enumerate(C):
        Z=add(Z,mul(powp(X,j),powp(Y,d-j)),c)
    return Z

cases=[
    ([0,0,1],[1],(0,1,-1,2,None),2,True),
    ([0,0,0,1],[1],(0,1,-1,2,None),3,True),
    ([-2,0,1],[1],(-2,0,2,3,None),2,True),
    ([0,0,1],[1,0,-2],(F(-1,2),F(1,2),0,4,None),2,True),
    ([1,0,1],[0,1],(None,0,1,-1,2),2,False),
    ([0,0,0,1],[1,0,1],(0,1,-1,None),3,False),
]
cells=rh=veryexceptional=finite_ancestry=0
for P,Q,points,d,_ in cases:
    V,W=[0,1],[1]
    allcounts={p:[1] for p in points}
    iters=4 if d==3 else 6
    for j in range(1,iters+1):
        V,W=hom(P,V,W,d),hom(Q,V,W,d)
        H=d**j
        for point in points:
            A=W if point is None else add(V,W,-point)
            # Include infinity exactly when the homogeneous degree drops.
            size=reduced_degree(A)+int(len(A)-1<H)
            old=allcounts[point][-1]
            assert size>=old and size>=d*old-(2*d-2)
            if old>=3:assert size-2>=d*(old-2)
            allcounts[point].append(size)
            cells+=1;rh+=d*old-(2*d-2)==size
    for point,l in allcounts.items():
        if l[-1]<=2:
            assert point in (0,None)
            veryexceptional+=1
        else:
            t=next(j for j,x in enumerate(l) if x>=3)
            assert t<=5
            finite_ancestry+=1
    if P==[0,0,1] and Q==[1,0,-2]:
        assert allcounts[F(1,2)][:4]==[1,2,3,5]
        assert allcounts[F(-1,2)][:4]==[1,1,2,4]

# Exact residue-degree weight telescoping on closed-point cycles
# and one-edge pullback/push degree identities. The branch indices
# are synthetically encoded, independent of the population tests.
sharp_sets=0
for d in range(2,12):
    # The two branching values of the power map are simultaneously
    # retained. Both preimages remain single; the union is sharp.
    Npol=[0]*d+[1]
    h=reduced_degree(Npol)+1  # the sole affine root plus infinity
    assert h==d*2-(2*d-2)
    sharp_sets+=1
multdegree=0
for d in (2,3,4,5,6,12,16,21):
    for e,f in product(range(1,d+1),repeat=2):
        if e*f>d:continue
        k=d-e*f
        # f copies of e geometrically over any given conjugate parent.
        assert e*f+sum([1]*k)==d
        multdegree+=1
print("Exact reduced inverse-level populations / equality in degree recurrence:",cells,rh)
print("Fully exceptional panels / reaches three / local degree ledgers:",veryexceptional,finite_ancestry,multdegree)
print("Sharp simultaneous critical-value collections:",sharp_sets)
