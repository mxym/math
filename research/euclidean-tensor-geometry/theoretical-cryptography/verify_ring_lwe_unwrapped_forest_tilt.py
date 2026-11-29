#!/usr/bin/env python3
"""Exact synthetic tilt checks and compressed log-polygon tests."""
from fractions import Fraction as F
from itertools import product
from math import ceil,floor,prod
from random import Random

import mpmath as mp

rng=Random(48520)


def bounds(cost,s,L,R):
    big=10**9
    return cost(s)-cost(s-1) if s>L else -big, cost(s+1)-cost(s) if s<R else big


def tilt_check():
    seen=0
    for t in range(85):
        n=2+t%3
        par={i:rng.randrange(0,i) for i in range(1,n)}
        dom=[(rng.randrange(-3,0),rng.randrange(1,4)) for j in range(n)]
        edge={j:(rng.randrange(-4,0),rng.randrange(1,5)) for j in par}
        # Zero is feasible, but generally not the optimizing assignment.
        def new(j):
            z=rng.randrange(-6,7)
            a=F(rng.randrange(0,12),3)
            b=F(rng.randrange(-8,9),5)
            return lambda x:a*(x-z)**2+b*x+(10**32 if j%2==0 else 0)
        U=[new(j) for j in range(n)]
        E={j:new(j+n) for j in par}
        feas=[x for x in product(*(range(a,b+1) for a,b in dom))
              if all(edge[j][0]<=x[j]-x[par[j]]<=edge[j][1] for j in par)]
        val=lambda x:sum(U[j](x[j]) for j in range(n))+sum(E[j](x[j]-x[par[j]]) for j in par)
        x0=min(feas,key=val)
        iu=[bounds(U[j],x0[j],*dom[j]) for j in range(n)]
        ie={j:bounds(E[j],x0[j]-x0[par[j]],*edge[j]) for j in par}
        sub={}
        child={}
        for j in reversed(range(n)):
            C=[w for w in par if par[w]==j]
            child[j]=C
            lo=sum(sub[w][0] for w in C)-iu[j][1]
            hi=sum(sub[w][1] for w in C)-iu[j][0]
            if j:
                a,b=ie[j]
            else:a=b=0
            sub[j]=(max(lo,a),min(hi,b))
            assert sub[j][0]<=sub[j][1]
        B={0:F(0)}
        A={}
        for j in range(n):
            C=child[j]
            V=-B[j]+sum(sub[w][0] for w in C)
            gap=max(F(0),iu[j][0]-V)
            for w in C:
                lo,hi=sub[w]
                inc=min(hi-lo,gap)
                B[w]=lo+inc
                gap-=inc
                V+=inc
            assert gap==0 and iu[j][0]<=V<=iu[j][1]
            A[j]=V
        for x in feas:
            c=[U[j](x[j])-U[j](x0[j])-A[j]*(x[j]-x0[j]) for j in range(n)]
            for j in par:
                d=x[j]-x[par[j]]
                d0=x0[j]-x0[par[j]]
                c.append(E[j](d)-E[j](d0)-B[j]*(d-d0))
            assert min(c)>=0 and sum(c)==val(x)-val(x0)
            seen+=1
    return seen


def first(lo,hi,p):
    a,b=lo-1,hi+1
    while b-a>1:
        m=(a+b)//2
        if p(m):b=m
        else:a=m
    return b


def compress(log,L,R,eta,B):
    mx=first(L,R-1,lambda k:log(k+1)<=log(k))
    if log(mx)<-B:return [],None
    l=first(L,mx,lambda k:log(k)>=-B)
    h=first(mx,R,lambda k:log(k)<-B)-1
    cuts={l,mx,h}
    for p,P,flip in [(l,mx,False),(mx,h,True)]:
        val=lambda x:log(p+P-x if flip else x)
        for k in range(-ceil(B/eta),1):
            end=first(p,P,lambda x:val(x)>=k*eta)
            z=p+P-end if flip else end
            for j in (z,z+1) if flip else (z-1,z):
                if l<=j<=h:cuts.add(j)
    cuts=sorted(cuts)
    if l==h:return [(l,h,F(0),log(l))],(l,h)
    P=[]
    for j,(a,b) in enumerate(zip(cuts,cuts[1:])):
        d=(log(b)-log(a))/(b-a)
        P.append((a,b-int(j<len(cuts)-2),d,log(a)-d*a))
    return P,(l,h)


def rat(x):
    return mp.mpf(x.numerator)/x.denominator


def lp(P,x):
    for l,h,a,b in P:
        if l<=x<=h:return a*x+b
    return None


def expval(P,x):
    z=lp(P,x)
    return mp.mpf(0) if z is None else mp.exp(rat(z))


def geom(a,b,l,r):
    c=r-l+1
    if a==0:return c*mp.exp(rat(b))
    u=abs(rat(a))
    k=r if a>0 else l
    return mp.exp(rat(a*k+b))*mp.expm1(-u*c)/mp.expm1(-u)


def tests():
    count=0
    pc=[]
    B=8
    eta=F(1,13)
    for i in range(32):
        H=7+i%19
        mid=F(rng.randrange(-10,11),3)
        a=F(rng.randrange(1,11),rng.randrange(9,30))
        c=F(-1,7)
        log=lambda h:c-a*(h-mid)**2
        P,iv=compress(log,-H,H,eta,B)
        assert iv is not None
        pc.append(P)
        for z in range(-H,H+1):
            v=lp(P,z)
            if v is None:
                assert log(z)<-B
            else:
                assert log(z)-eta<=v<=log(z)
            if all(lp(P,x) is not None for x in (z-1,z,z+1)):
                assert lp(P,z)*2>=lp(P,z-1)+lp(P,z+1)
            count+=1
    count2=0
    for a,b in zip(pc,pc[1:]):
        for z in range(-14,15):
            T=mp.mpf(0)
            for l,r,u,v in a:
                for L,R,U,V in b:
                    p,P=max(l,z-R),min(r,z-L)
                    if p<=P:T+=geom(u-U,v+V+U*z,p,P)
            want=sum(expval(a,x)*expval(b,z-x) for x in range(-35,36))
            assert abs(T-want)<mp.mpf("1e-52")
            count2+=1
    I=2**179
    v=F(1,2**251)
    a=geom(v,F(0),0,I-1)
    b=geom(-v,v*(I-1),0,I-1)
    assert abs(mp.log(a/b))<mp.mpf("1e-52")
    assert I<a<I*(1+mp.mpf(2)**-70)
    return count,count2


if __name__=="__main__":
    mp.mp.dps=75
    print("PASS exact tilt assignments / log-concave compression and convolution =",
          tilt_check(),tests())
