#!/usr/bin/env python3
"""Exact synthetic checks of the conditional rank certificate."""
from fractions import Fraction as F
from itertools import product
from random import Random


def rank(rows,p,r):
    a=[list(x) for x in rows]
    assert all(len(x)==r for x in a)
    k=0
    for j in range(r):
        i=next((i for i in range(k,len(a)) if a[i][j]%p),None)
        if i is None:
            continue
        a[k],a[i]=a[i],a[k]
        z=pow(a[k][j]%p,-1,p)
        a[k]=[v*z%p for v in a[k]]
        for i in range(k+1,len(a)):
            z=a[i][j]%p
            a[i]=[(x-z*y)%p for x,y in zip(a[i],a[k])]
        k+=1
    return k


def fixed_images(W,A,p,d,r,k):
    # W[i][h] is the coefficient-h row of the representation of w_i(v).
    # A[i][j] supplies coefficients of a_{ij}, in increasing valuation.
    M=[[[0]*r for _ in range(d)] for j in range(k)]
    for i in range(len(W)):
        for j in range(k):
            for b,z in enumerate(A[i][j]):
                for h in range(d-b):
                    M[j][h+b]=[(x+z*y)%p for x,y in zip(M[j][h+b],W[i][h])]
    return M


def pencil_ranks(W,A,p,d,r,k):
    bs=[len(row[0]) for row in A]
    M=fixed_images(W,A,p,d,r,k)
    ranks=[]
    def q(h,j):
        return rank([v for i,b in enumerate(bs) for v in W[i][:max(0,h-b)]]
                    +[x for m in M for x in m[:j]],p,r)
    for h in range(d):
        ranks.extend((q(h,h),q(h+1,h)))
    ranks.append(q(d,d))
    return tuple(ranks)


def moment(W,A,p,d,r,k):
    z=pencil_ranks(W,A,p,d,r,k)
    ex=sum(F(p**(r-z[2*h])-p**(r-z[2*h+1]),p**(k*(d-h)))
           for h in range(d))+p**(r-z[-1])-1
    return ex/(p-1)


def direct_count(W,A,p,d,r,k):
    M=fixed_images(W,A,p,d,r,k)
    return F(p**(r-rank([v for m in M for v in m],p,r))-1,p-1)


def completions(A,p,d,k):
    allpref=[list(row) for row in A]
    gaps=[d-len(row[j]) for row in A for j in range(k)]
    for tail in product(range(p),repeat=sum(gaps)):
        t=iter(tail)
        yield [[a+tuple(next(t) for z in range(d-len(a))) for a in row]
               for row in allpref]


def exhaustive():
    rng=Random(837865)
    counts=0
    allC=0
    for p,d,ell,r,k in ((2,2,2,2,1),(2,3,2,2,1),(3,2,2,2,1),
                         (2,2,2,2,2),(3,2,2,2,2),(2,3,3,2,2)):
        for bb in product(range(d+1),repeat=ell):
            if sum(d-b for b in bb)*k>10:
                continue
            for trial in range(3):
                W=[[[rng.randrange(p) for j in range(r)]
                     for h in range(d)] for i in range(ell)]
                A=[[tuple(rng.randrange(p) for h in range(b)) for j in range(k)]
                   for b in bb]
                cc=[direct_count(W,AA,p,d,r,k) for AA in completions(A,p,d,k)]
                avg=sum(cc)/len(cc)
                assert moment(W,A,p,d,r,k)==avg
                for i,b in enumerate(bb):
                    if b==d:
                        continue
                    vals=[]
                    for alpha in product(range(p),repeat=k):
                        AA=[row.copy() for row in A]
                        AA[i]=[u+(x,) for u,x in zip(AA[i],alpha)]
                        vals.append(moment(W,AA,p,d,r,k))
                    assert sum(vals)/len(vals)==avg
                allC+=len(cc)
                counts+=1
    return counts,allC


def construct(Ws,A,p,d,k,force_generic=False):
    A=[row.copy() for row in A]
    V=sum(d-len(row[0]) for row in A)
    D=(2*d+1)*sum(r for r,_ in Ws)
    L=(d+1)*sum(r for r,_ in Ws)
    def obj(AA):
        return sum(moment(W,AA,p,d,r,k) for r,W in Ws)
    assert obj(A)<1
    generic=(p>=4*(V+1)*(D+L+1)) or force_generic
    if generic:
        assert p>D
        assert obj(A)<=F(L,p)
    for i in range(len(A)):
        while len(A[i][0])<d:
            old=A[i]
            if generic:
                vals=[]
                for alpha in product(range(D+1),repeat=k):
                    A[i]=[u+(v,) for u,v in zip(old,alpha)]
                    rr=sum((pencil_ranks(W,A,p,d,r,k) for r,W in Ws),())
                    vals.append((rr,A[i]))
                R=tuple(max(x) for x in zip(*(rr for rr,_ in vals)))
                A[i]=next(a for rr,a in vals if rr==R)
            else:
                vals=[]
                for alpha in product(range(p),repeat=k):
                    A[i]=[u+(v,) for u,v in zip(old,alpha)]
                    vals.append((obj(A),A[i]))
                A[i]=min(vals,key=lambda a:a[0])[1]
    assert obj(A)==0
    for r,W in Ws:
        assert direct_count(W,A,p,d,r,k)==0
    return generic


def constructions():
    rng=Random(207891)
    r=2
    counts=[0,0]
    for p,k,d,ell,t in ((2,1,4,2,2),(3,1,3,2,2),(5,2,2,3,2),
                         (1009,1,3,2,2),(1009,2,2,2,1)):
        for trial in range(8):
            Ws=[(r,[[[rng.randrange(p) for j in range(r)]
                      for h in range(d)] for i in range(ell)])
                for _ in range(t)]
            A=[[tuple() for j in range(k)] for i in range(ell)]
            if sum(moment(W,A,p,d,rr,k) for rr,W in Ws)<1:
                counts[construct(Ws,A,p,d,k)]+=1
    # A feasible example outside the sufficient threshold.
    A=[[tuple()]]
    W=[[[1,0],[0,1]]]
    assert moment(W,A,2,2,2,1)==1
    assert direct_count(W,[[(1,0)]],2,2,2,1)==0
    return counts


if __name__=="__main__":
    print("PASS conditional exact profiles / full assignments:",*exhaustive())
    print("PASS constructed public designs (small/large field):",*constructions())
