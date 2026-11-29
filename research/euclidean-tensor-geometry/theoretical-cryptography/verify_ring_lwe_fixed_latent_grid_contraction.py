#!/usr/bin/env python3
"""Verify small rational grids, noisy monotone cuts and Gaussian cost binning."""
from fractions import Fraction as F
from math import ceil, floor, log2
from itertools import product
from collections import defaultdict
from random import Random

import mpmath as mp

rng=Random(35552917)


def nearest(x):
    return x-floor(x+F(1,2))


def pieces():
    count=0
    for _ in range(180):
        q=rng.randint(3,79)
        m=rng.randint(1,7)
        Y=[F(rng.randint(0,999),1000) for i in range(m)]
        D=[rng.randint(-7,7) for _ in range(m)]
        cuts={F(0),F(1)}
        for a,b in zip(Y,D):
            if b==0: continue
            u,v=sorted((a,a-b))
            for k in range(ceil(2*u),floor(2*v)+1):
                cuts.add((a-F(k,2))/b)
        cs=sorted(cuts)
        for a,b in zip(cs,cs[1:]):
            inds=range(ceil(a*q),ceil(b*q))
            if not inds: continue
            x=(a+b)/2
            for y,d in zip(Y,D):
                shift=floor(y-d*x+F(1,2))
                v=[y-d*F(h,q)-shift for h in inds]
                assert all(abs(u)==abs(nearest(y-d*F(h,q))) for h,u in zip(inds,v))
                g=list(map(abs,v))
                assert g==sorted(g) or g==sorted(g,reverse=True)
                count+=len(v)
    return count


def bsearch(L,U,pred):
    a,b=L-1,U+1
    while b-a>1:
        m=(a+b)//2
        if pred(m): b=m
        else: a=m
    return b


def noisy_cuts():
    checks=0
    for _ in range(550):
        n=rng.randint(1,120)
        q=F(1,rng.randint(4,37))
        f=sorted(F(rng.randint(0,10000),10000) for i in range(n))
        err=[q*F(rng.randint(-1000,1000),32000) for _ in range(n)]
        split={0,n}
        for j in range(ceil(1/q)+1):
            level=j*q
            j0=bsearch(0,n-1,lambda i:f[i]+err[i]>=level)
            split.add(j0)
            assert all(x<=level+q/32 for x in f[:j0])
            assert all(x>=level-q/32 for x in f[j0:])
        u=sorted(split)
        for i,j in zip(u,u[1:]):
            assert f[j-1]-f[i]<2*q
            checks+=1
    return checks


def quadratic():
    count=0
    delta=F(1,55)
    E=lambda x:mp.exp(-mp.mpf(x.numerator)/x.denominator)
    for _ in range(150):
        q=rng.randint(3,170)
        a=F(rng.randint(0,30),rng.randint(1,5000))
        b=F(rng.randint(-120,120),rng.randint(1,500))
        left=rng.randrange(q); right=rng.randrange(left,q)
        Q=lambda h:a*h*h+b*h
        if a:
            v=-b/(2*a)
            opts={max(left,min(right,d)) for d in (floor(v),ceil(v))}
        else:
            opts={left,right}
        h0=min(opts,key=Q)
        v0=Q(h0)
        D=lambda h:Q(h)-v0
        dc=ceil(log2(8*q/float(delta)))
        nb=ceil(dc/delta)
        masses=[0]*(nb+1)
        for L,U,R in [(left,h0,True),(h0+1,right,False)]:
            if L>U: continue
            d=(lambda h:D(L+U-h)) if R else D
            assert all(d(h)<=d(h+1) for h in range(L,U))
            for j in range(nb+1):
                i=bsearch(L,U,lambda k:d(k)>=j*delta)
                i1=bsearch(L,U,lambda k:d(k)>=(j+1)*delta)
                masses[j]+=i1-i
        est=sum(h*E(j*delta) for j,h in enumerate(masses))
        exact=sum(E(D(h)) for h in range(left,right+1))
        assert abs(mp.log(est/exact))<mp.mpf(".03")
        count+=1
    # A purely arithmetic wide-grid case verifies that bisection uses bit length.
    U=(1<<400)+16
    for b in (0,1,(1<<399),U,U+1):
        assert bsearch(0,U,lambda i:i>=b)==b
    return count


def corrections():
    count=0
    for t in map(mp.mpf,("1e-20","0.001",".5","1","5","1000000")):
        V=[mp.mpf(k)/60 for k in range(31)]
        if t<=1:
            r=lambda v:mp.log(sum(mp.exp(-mp.pi**2*(u*u+2*u*v)/t)
                                  for u in range(-5,6)))
            g=lambda v:r(v)-r(mp.mpf(0))
        else:
            f=lambda v:mp.jtheta(3,mp.pi*v,mp.exp(-t))
            g=lambda v:mp.log(f(v)/f(0))+mp.pi**2*v*v/t
        u=[g(v) for v in V]
        assert all(0<=x<3 for x in u)
        assert all(a<=b+mp.mpf("1e-40") for a,b in zip(u,u[1:]))
        count+=len(u)
    return count


def parity():
    total=0
    for it in range(120):
        dim=rng.choice((2,3))
        q=rng.randint(3,9)
        r=rng.randrange(1,dim+1)
        B=[[rng.randrange(-5,6) for _ in range(dim)] for _ in range(r)]
        W=[F(rng.randrange(1,10),rng.randrange(1,17)) for _ in range(r)]
        if it%6==0:
            W[0]*=1<<120
        v0=[F(rng.randrange(-13,17),rng.randrange(1,11)) for _ in range(r)]
        C=[rng.randint(-3,3) for i in range(dim)]
        M=rng.randint(0,5)
        dot=lambda x,y:sum(a*b for a,b in zip(x,y))
        V=[x for x in product(range(q),repeat=dim) if dot(C,x)<=M]
        assert V
        Q=lambda x:sum(w*(dot(b,x)+v)**2 for w,b,v in zip(W,B,v0))+(1<<150)
        E={x:Q(x) for x in V}
        x0=min(V,key=E.get); emin=E[x0]
        cutoff=ceil(log2(16*q**dim/.01))
        classes=defaultdict(list)
        for x in V:
            classes[tuple(a%2 for a in x)].append(x)
        bins=defaultdict(int)
        near=0
        delta=F(1,10000)
        for points in classes.values():
            vc=min(points,key=E.get); ec=E[vc]
            if ec-emin>cutoff:
                continue
            scales=[]
            for w in W:
                s=F(1)
                while 4*s*s<=w: s*=2
                while s*s>w: s/=2
                assert 1<=w/(s*s)<4
                scales.append(s)
            for x in points:
                diff=tuple(a-b for a,b in zip(x,vc))
                forms=[dot(b,diff) for b in B]
                metric=sum(w*a*a for w,a in zip(W,forms))
                affine=2*sum(w*a*(dot(b,vc)+v) for w,b,v,a in zip(W,B,v0,forms))
                assert metric+affine==E[x]-ec
                if E[x]-emin<=cutoff:
                    z=tuple((a+b)//2 for a,b in zip(x,vc))
                    assert all((a+b)%2==0 for a,b in zip(x,vc))
                    assert z in E and metric<=4*cutoff and -4*cutoff<=affine<=cutoff
                    near+=1
                u=[s*a for s,a in zip(scales,forms)]
                box=ceil(4*cutoff**.5)+1
                if any(abs(s)>box for s in u) or affine< -4*cutoff-1 or affine>cutoff+1:
                    assert E[x]-emin>cutoff
                    continue
                U=[(s//delta)*delta for s in u]
                v=(affine//delta)*delta
                app=ec-emin+v+sum(w/(s*s)*a*a for w,s,a in zip(W,scales,U))
                assert abs(app-(E[x]-emin))<F(7,100)
                bins[app]+=1
        assert near>0
        e=lambda x:mp.exp(-mp.mpf(x.numerator)/x.denominator)
        appr=sum(e(c)*s for c,s in bins.items())
        exact=sum(e(v-emin) for v in E.values())
        assert abs(mp.log(appr/exact))<mp.mpf(".075")
        total+=near
    return total


def shared_windings():
    total=0
    for it in range(45):
        d=rng.choice((1,2,3)); r=rng.choice((1,2,3)); q=rng.randint(3,8)
        H=[[rng.randrange(-(1<<200),1<<200) for j in range(d)] for i in range(r)]
        lam=[rng.randint(-5,5) for i in range(r)]
        a=[rng.randint(-5,5) for j in range(d)]
        B=[sum(l*H[i][j] for i,l in enumerate(lam))+a[j] for j in range(d)]
        dot=lambda v,w:sum(x*y for x,y in zip(v,w))
        for h in product(range(q),repeat=d):
            y=[dot(row,h) for row in H]
            du=[v//q for v in y]
            rem=[v-q*u for v,u in zip(y,du)]
            assert all(0<=v<q for v in rem)
            red=dot(lam,rem)+dot(a,h)
            assert (dot(B,h)-red)%q==0
            assert abs(red)<=q*(sum(map(abs,lam))+sum(map(abs,a)))
            total+=1
    return total


if __name__=="__main__":
    mp.mp.dps=43
    print("PASS phase samples / noisy cuts / quadratic runs / scalar corrections =",
          pieces(),noisy_cuts(),quadratic(),corrections(), "; parity boxes =",parity(),"; lift cases =",shared_windings())
