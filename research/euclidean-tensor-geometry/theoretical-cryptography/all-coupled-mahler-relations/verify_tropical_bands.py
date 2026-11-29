#!/usr/bin/env python3
"""Exact finite controls for balanced fans, band adjacency and rational lattices."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random


def add(a,b,k=1):
    return tuple(x+k*y for x,y in zip(a,b))


def rank(A):
    A=[list(map(F,r)) for r in A]
    if not A: return 0
    j=0
    for k in range(len(A[0])):
        pivot=next((i for i in range(j,len(A)) if A[i][k]),None)
        if pivot is None: continue
        A[j],A[pivot]=A[pivot],A[j]
        a=A[j][k]
        A[j]=[x/a for x in A[j]]
        for i in range(j+1,len(A)):
            if A[i][k]: A[i]=list(add(A[i],A[j],-A[i][k]))
        j += 1
        if j==len(A): break
    return j


def coker(A):
    """Return a basis of right nullspace by exact Gauss-Jordan."""
    B=[list(map(F,a)) for a in A]
    n=len(B[0])
    piv=[]
    for k in range(n):
        j=len(piv)
        u=next((i for i in range(j,len(B)) if B[i][k]),None)
        if u is None: continue
        B[j],B[u]=B[u],B[j]
        a=B[j][k]
        B[j]=[x/a for x in B[j]]
        for i in range(len(B)):
            if i!=j and B[i][k]: B[i]=list(add(B[i],B[j],-B[i][k]))
        piv.append(k)
    out=[]
    for k in sorted(set(range(n))-set(piv)):
        v=[F(0)]*n
        v[k]=F(1)
        for u,j in enumerate(piv): v[j]=-B[u][k]
        out.append(v)
    return out


def fans():
    rng=Random(721717)
    side_tests=fan_types=0
    rays=((1,0),(0,1),(-1,-1))
    for k,l in product((1,2,3),(1,2)):
        n=2*k+l
        I=[[int(i==j) for j in range(n)] for i in range(n)]
        for trial in range(12):
            # Store a unimodular coordinate change as a list of column shears;
            # the inverse is applied independently from the reversed list.
            ops=[(*rng.sample(range(n),2),rng.choice((-3,-1,1,2))) for _ in range(8)]
            def shear(w,inv=False):
                x=list(w)
                for i,j,u in reversed(ops) if inv else ops:
                    x[i] += (-u if inv else u)*x[j]
                return tuple(x)

            L=[shear(e) for e in I[2*k:]]
            B=[[] for i in range(k)]
            for i in range(k):
                for s,t in rays:
                    B[i].append(shear(tuple(s*int(j==2*i)+t*int(j==2*i+1) for j in range(n))))
            tops=[L+list(v) for v in product(*B)]
            annihilator=[w for E in tops for w in coker(E)]
            assert n-rank(annihilator)==l
            assert all(sum(a*b for a,b in zip(v,w))==0 for v in L for w in annihilator)
            # For each codim-one cone the three primitive rays add to zero.
            for i in range(k):
                assert all(sum(v[j] for v in B[i])==0 for j in range(n))
                assert all(gcd(*v)==1 for v in B[i])
            # Support invariant under the entire L, while translation by a
            # quotient ray need not preserve it. Compare rational membership.
            def onray(x,y):
                return (y==0 and x>=0) or (x==0 and y>=0) or (x==y<=0)
            def member(v):
                x=shear(v,True)
                return all(onray(*x[2*i:2*i+2]) for i in range(k))
            for s in range(32):
                a=tuple(rng.randrange(-2,3) for _ in range(n))
                if s%2==0:
                    a=list(a)
                    for i in range(k):
                        v=rng.choice(rays); z=rng.randrange(0,4)
                        a[2*i:2*i+2]=[z*v[0],z*v[1]]
                w=shear(a)
                z=w
                for v in L: z=add(z,v,F(rng.randrange(-9,10),3))
                assert member(z)==member(w)
                side_tests += 1
            assert member(B[0][0]) and not member(add(B[0][0],B[0][1]))
            fan_types+=1
    return fan_types,side_tests


def band_profiles():
    comparisons=balanced_adjacent=nonlocal_ties=0
    for slopes in ((0,1,2),(0,2,5),(1,3,4,7),(0,1,2,5,6)):
        active={d:[] for d in range(1,8)}
        for v in product(range(4),repeat=len(slopes)):
            if sum(v) in active:
                active[sum(v)].append(v)
        def value(v):
            return sum(a*b for a,b in zip(v,slopes))
        for V in active.values():
            for u in V:
                pref=value(u)
                for v in V:
                    distance=sum(abs(a-b) for a,b in zip(u,v))
                    if distance==2:
                        assert pref!=value(v)
                        comparisons+=1
                    elif distance>=4 and pref==value(v):
                        nonlocal_ties+=1
                # Adjacent total subspace spans can have several possible
                # common codimension-one fusion profiles. Test each pair of
                # additions to this common profile in its own right.
                for i,j in product(range(len(slopes)),repeat=2):
                    t=tuple(a+int(k==i) for k,a in enumerate(u))
                    s=tuple(a+int(k==j) for k,a in enumerate(u))
                    if value(t)==value(s):
                        assert t==s
                        balanced_adjacent+=1
    assert nonlocal_ties
    return comparisons,balanced_adjacent,nonlocal_ties


def finite_index_bands():
    checks=nonunimodular=0
    for p,c,k in product((2,3,5,7),(-5,-3,-1,1,2,3,7),(1,2,3)):
        # M(e1)=p e1 and M(v2)=p^(k+1) v2. Primitive bands of
        # characters form a full-rank, generally nonunimodular lattice.
        A=p
        B=p**(k+1)
        g=gcd(c,B-A)
        v2=(c//g,(B-A)//g)
        r1=(v2[1],-v2[0])
        r2=(0,1)
        M=((A,c),(0,B))
        def act(v):
            return tuple(sum(a*b for a,b in zip(row,v)) for row in M)
        def contr(v):
            return tuple(sum(a*b for a,b in zip(row,v)) for row in zip(*M))
        assert act(v2)==tuple(B*a for a in v2)
        assert contr(r1)==tuple(A*a for a in r1) and contr(r2)==(0,B)
        assert gcd(*v2)==1
        assert sum(a*b for a,b in zip(v2,r1))==0
        assert rank([r1,r2])==2
        D=r1[0]
        assert D>0
        # Check independent finite group counts only; these are not used
        # to infer a separable degree from just the index in char p.
        for q in (5,7,11,12):
            image={((D*x+r1[1]*y)%q,y) for x,y in product(range(q),repeat=2)}
            assert len(image)==q*q//gcd(D,q)
        checks+=1
        nonunimodular+=D!=1
    return checks,nonunimodular


print("Unimodular fan products / rational lineality checks:",*fans())
print("Distinct adjacent changes / equal-slope forced matches / nonlocal ties:",*band_profiles())
print("Signed two-band couplings / nonunimodular character sums:",*finite_index_bands())
