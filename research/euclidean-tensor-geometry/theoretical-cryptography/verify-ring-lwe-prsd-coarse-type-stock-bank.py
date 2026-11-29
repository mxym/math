#!/usr/bin/env python3
"""Finite exact volume/interval checks; no lattice sampler."""
from fractions import Fraction as F
from itertools import product, combinations
from random import Random


def mm(a,b):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]


def tp(a):
    return list(map(list,zip(*a)))


def det_inv(a):
    a=[[F(x) for x in row]+[F(i==j) for j in range(len(a))]
       for i,row in enumerate(a)]
    n=len(a)
    d=F(1)
    for j in range(n):
        i=next((i for i in range(j,n) if a[i][j]),None)
        if i is None:
            return F(0),None
        if i!=j:
            a[i],a[j]=a[j],a[i]
            d=-d
        v=a[j][j]
        d*=v
        a[j]=[b/v for b in a[j]]
        for i in range(n):
            if i!=j and a[i][j]:
                v=a[i][j]
                a[i]=[b-v*c for b,c in zip(a[i],a[j])]
    return d,[r[n:] for r in a]


def pmat(a,ix):
    return [[a[i][j] for j in ix] for i in ix]


def psd(a):
    n=len(a)
    return all(det_inv(pmat(a,ix))[0]>=0
               for k in range(1,n+1) for ix in combinations(range(n),k))


def full_matrices():
    rng=Random(171)
    identity=[[int(i==j) for j in range(4)] for i in range(4)]
    checks=passing=0
    blocks=((0,),(1,2),(3,))
    for j in range(210):
        b=[[F(rng.randrange(-7,8),4) for i in range(3)] for _ in range(4)]
        bb=mm(b,tp(b))
        C=[[x+y for x,y in zip(row,ir)] for row,ir in zip(bb,identity)]
        D,A=det_inv(C)
        assert D>=1 and mm(C,A)==identity
        # Squared capacity is distinguished from covariance.
        cap=[1/det_inv(pmat(A,i))[0] for i in blocks]
        assert all(t>=1 for t in cap)
        assert D>=cap[0]*cap[1]*cap[2]
        for i,s in product(range(len(blocks)),(F(1),F(9,8),F(5,4),F(2))):
            target_vol_sq=s**(2*len(blocks[i]))
            diff=[[C[u][v]-int(u==v)*(s*s if u in blocks[i] else 1)
                   for v in range(4)] for u in range(4)]
            if psd(diff):
                assert D >= cap[i] >= target_vol_sq
                passing+=1
            checks+=1
    assert passing>=210*3
    return checks,passing


def intervals():
    c=0
    for y,extra,D in product(product(range(5),repeat=3),range(5),range(1,6)):
        b=sum(y)+extra
        w=max(0,b-D)
        covered=sum(max(0,yi-w) for yi in y)
        assert covered<=D
        for i,yi in enumerate(y):
            if yi>D and w<=yi:
                for j,yj in enumerate(y):
                    if i!=j:
                        assert b-D>yj
        c+=1
    for D,delta,T,w in product(range(1,12),range(1,6),range(1,20),range(7)):
        indices=[i for i in range(T+1) if w<=i*delta<=w+D]
        assert len(indices)<=1+D//delta
        high=[i for i in range(T+1) if i*delta>D]
        assert len(high)==max(0,T-D//delta)
        c+=1
    return c


def finite_rejection():
    count=0
    for condition,t in product((F(1,2),F(2,3),F(5,8)),range(1,8)):
        xs=list(product(range(-2,3),repeat=2))
        proposal=[condition**(x*x+y*y) for x,y in xs]
        target=[condition**(x*x+(t+1)*y*y) for x,y in xs]
        weights=[condition**(t*y*y) for x,y in xs]
        for p,q,w in zip(proposal,target,weights):
            assert p*w==q and 0<w<=1
            assert (p/sum(proposal))*w/(sum(target)/sum(proposal))==q/sum(target)
            count+=1
    return count


if __name__=="__main__":
    print("PASS full matrices / mesh intervals / rejection weights:",
          full_matrices(), intervals(), finite_rejection())
