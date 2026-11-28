#!/usr/bin/env python3
"""Check phased and nilpotent segment identities and small exact sum encodings."""
from itertools import product
from math import comb
from random import Random

def mv(A,x):
    return tuple(sum(a*b for a,b in zip(row,x)) for row in A)

def add(x,y):
    return tuple(a+b for a,b in zip(x,y))

def obs(A,words):
    out=(0,)*len(A)
    for a in reversed(words):
        out=add(mv(A,out),a)
    return out

def adv(A,x,i):
    for _ in range(i):
        x=mv(A,x)
    return x

def multiply(A,B):
    return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*B))
                 for row in A)

def power(A,n):
    B=tuple(tuple(int(i==j) for j in range(len(A))) for i in range(len(A)))
    for _ in range(n):
        B=multiply(B,A)
    return B

def main():
    rng=Random(8331)
    checks=periods=cuts=labels=0
    A=((2,1),(0,2))
    Q=((0,-1),(1,0))
    Z=((0,1),(0,0))
    for _ in range(550):
        for T,which in ((A,0),(Q,1),(Z,2)):
            v=tuple(tuple(rng.randrange(-2,3) for _ in range(2))
                    for _ in range(rng.randrange(1,5)))
            left=((1,0),(0,-1),(2,1))[:rng.randrange(4)]
            right=((1,1),)
            h=rng.randrange(9)
            truth=obs(T,left+v*h+right)
            if which==0:
                # Check the geometric-series relation multiplying out T^l-I.
                l=len(v)
                a=obs(T,v)
                b=obs(T,v*h)
                lhs=tuple(j-k for j,k in zip(adv(T,b,l),b))
                rhs=tuple(j-k for j,k in zip(adv(T,a,l*h),a))
                assert lhs==rhs
                assert truth==add(add(obs(T,left),adv(T,b,len(left))),
                                  adv(T,obs(T,right),len(left)+l*h))
                checks+=1
            elif which==1:
                z,r=divmod(h,4)
                profile=add(tuple(z*t for t in obs(T,v*4)),obs(T,v*r))
                assert truth==add(add(obs(T,left),adv(T,profile,len(left)%4)),
                                  adv(T,obs(T,right),(len(left)+len(v)*r)%4))
                periods+=1
            else:
                assert truth==obs(T,(left+v*min(h,2)+right)[:2])
                cuts+=1
    # One binary-integer hard encoding, tested both ways on all short counts.
    for _ in range(40):
        weights=[rng.randrange(1,17) for _ in range(3)]
        target=rng.randrange(0,51)
        k=1+target+3*max(weights)
        r=8
        base=[k*(r**3+r**i) for i in range(3)]
        values=[a for i,w in enumerate(weights) for a in (base[i],base[i]+w)]
        final=sum(base)+target
        exact=any(sum(a*x for a,x in zip(values,ts))==final for ts in
                  product(range(4),repeat=6) if sum(ts)<=3)
        subset=any(sum(a*x for a,x in zip(weights,ts))==target for ts in
                   product((0,1),repeat=3))
        assert exact==subset
        labels+=1
    print("geometric segments / periodic branches / nilpotent cutoffs / sum panels:",
          checks,periods,cuts,labels)

def compositions(n,k):
    if k==1:
        yield (n,)
        return
    for i in range(n+1):
        for tail in compositions(n-i,k-1):
            yield (i,)+tail

def shape(counts):
    d,m,y0,x,y1,y2,y3,z=counts
    def moment(start,k):
        return k*start+k*(k-1)//2
    st=d+m
    u=st+y0+x
    v=u+y1
    w=v+y2
    l=(moment(st,y0)+moment(w,y3)+z,y0+y3,d,y0,x,y1,y2,y3)+counts
    r=(moment(u,y1)+moment(v,y2),y1+y2,m,m,m,m,m,m)+counts
    return l,r

def growth_fixtures():
    panels=represented=0
    for n in range(11):
        left=set()
        right=set()
        for counts in compositions(n,8):
            p,q=shape(counts)
            left.add(p)
            right.add(q)
        binom=comb(n+7,7)
        assert len(left)==len(right)==binom
        assert len(left|right)==2*binom-int(n in {0,8})
        panels+=1
        represented+=binom
    for m in range(25):
        counts=(m,m,m,m,m,m,m,m*m)
        assert sum(counts)==m*m+7*m and len(set(shape(counts)))==1
    print("exact output-growth panels / per-branch counts / sparse witnesses:",
          panels,represented,25)

if __name__=="__main__":
    main()
    growth_fixtures()
