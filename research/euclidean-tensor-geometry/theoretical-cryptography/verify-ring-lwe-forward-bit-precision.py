#!/usr/bin/env python3
"""Small exact checks of forward partition, precision, and character identities.

No real observation is used. This is not a search optimizer or a density oracle.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from math import comb
from random import Random

def shift(v,h,q=3):
    n=len(v)
    r=[0]*n
    for i,x in enumerate(v):
        a,j=divmod(i+h,n)
        r[j]=x*(-1)**a%q
    return tuple(r)

def diff(v,h):
    return tuple((x-y)%3 for x,y in zip(v,shift(v,h)))

def active_grid_edges(W):
    out=[]
    for y in range(W):
        for x in range(W):
            i=x+W*y
            if x:
                out.append((1,i))
            if y:
                out.append((W,i))
    return out

def exact_routed_forward():
    W=2
    d=W*W
    labels=list(product(range(3),repeat=d))
    choices=active_grid_edges(W)
    cnt=0
    term=0
    f0,f1=F(5,4),F(7,8)
    w=(f0/f1)**3
    for mask in range(1<<len(choices)):
        marked={x for j,x in enumerate(choices) if mask>>j&1}
        rows=[]
        for h in (1,W):
            for j in range(3):
                y=tuple(0 if (h,i) in marked else j for i in range(d))
                rows.append((h,j,shift(y,j)))
        accum=F(0)
        tot=F(0)
        constant=(f0*f1**2)**(2*d-len(marked))*f1**(3*len(marked))
        for s in labels:
            val=F(1)
            for h,j,y in rows:
                u=shift(diff(s,h),j)
                for zi,ui in zip(y,u):
                    val*=f0 if zi==ui else f1
            m=sum(s[i]==s[i-h] for h,i in marked)
            assert val==constant*w**m
            accum+=val
            tot+=w**m
            term+=1
        assert accum/3**d==constant*tot/3**d
        cnt+=1
    # Distinct six row supports and unique highest terms for the full
    # dimensions stated in the proof.
    for W in (8,16,32):
        d=W*W
        assert len({tuple(sorted((j,j+h))) for h in (1,W) for j in range(3)})==6
        for h in (1,W):
            assert d%h==0
            for i in range(h,d):
                v=tuple(int(k==i-h) for k in range(d))
                assert diff(v,h)[i]==2
    return cnt,term

def recover(z,x,m):
    out=[]
    for j in range(m+1):
        old=int(z+F(1,2))
        assert abs(z-old)<F(1,8)
        out.append(old)
        z=(z-old)/x
    return out

def radix_checks():
    cnt=0
    for d in (2,3,4):
        pairs=list(combinations(range(d),2))
        for mask in range(1<<len(pairs)):
            edges=[e for k,e in enumerate(pairs) if (mask>>k)&1]
            m=len(edges)
            p=[0]*(m+1)
            for s in product(range(3),repeat=d):
                p[sum(s[i]==s[j] for i,j in edges)]+=1
            A=[sum(p[k]*comb(k,j) for k in range(j,m+1)) for j in range(m+1)]
            B=1<<(4*d)
            x=F(19,1<<(32+8*d))
            z=sum(a*x**j for j,a in enumerate(A))
            dx=x**(m+2)/(1<<16)
            dz=x**(m+1)/(1<<8)
            for dxsgn,dzsgn in product((-1,1),repeat=2):
                xr=x+dxsgn*dx
                zr=z+dzsgn*dz
                assert B*xr/(1-xr)<F(1,16)
                recovered=recover(zr,xr,m)
                assert recovered==A
                assert sum((-1)**j*a for j,a in enumerate(recovered))==p[0]
                cnt+=1
    return cnt

def character_tests():
    # F(X)=sum_s X^<M^T k,s> (mod X^q-1). Nonzero test one
    # nonzero coordinate, making (X^v-1)F(X)=0 exactly;
    # at a primitive qth root this forces the required zero.
    rng=Random(1928)
    ncheck=0
    for q,r in product(range(2,10),range(1,5)):
        for _ in range(12):
            v=[rng.randrange(q) for _ in range(r)]
            p=Counter(sum(u*w for u,w in zip(v,s))%q
                      for s in product(range(q),repeat=r))
            if any(v):
                g=next(x for x in v if x)
                assert all(p[i]==p[(i-g)%q] for i in range(q))
            else:
                assert p=={0:q**r}
            ncheck+=1
    return ncheck

def depth_and_bit_margins():
    ncheck=0
    for d in (64,256,1024,4096,16384):
        t=64*d
        P=512*d*d
        assert 4*d+8-P+(2*t+1)*2*d<=-4
        assert 4*d+6-t<=-4
        for m in range(0,2*d+1,max(d//4,1)):
            assert 2*d+m<=4*d
            ncheck+=1
    # Exact order at the first dyadic levels used for the one-row contrast.
    for j in range(2,15):
        d=1<<j
        assert pow(3,d//2,2*d)==1 and pow(3,d//4,2*d)!=1
    return ncheck,13

if __name__=="__main__":
    print("PASS exact graph/forward identities:",*exact_routed_forward())
    print("PASS signed-error coefficient rounding:",radix_checks())
    print("PASS composite character identities:",character_tests())
    print("PASS precision budgets and dyadic orders:",*depth_and_bit_margins())
