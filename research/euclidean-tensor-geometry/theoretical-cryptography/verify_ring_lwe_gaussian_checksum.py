#!/usr/bin/env python3
"""Synthetic checks of tilt, central mass, broad smoothing and periodic bins."""
from collections import defaultdict
from fractions import Fraction as F
from math import ceil, log2
from random import Random

import mpmath as mp

rng=Random(159165)


def laws(s,c,k=1,radius=55):
    b=int(mp.nint(c))
    w={n:mp.exp(-k*(n-c)**2/s) for n in range(b-radius,b+radius+1)}
    den=sum(w.values())
    return {n:p/den for n,p in w.items()},den


def convolve(a,b):
    c=defaultdict(mp.mpf)
    for i,x in a.items():
        for j,y in b.items():
            c[i+j]+=x*y
    return dict(c)


def tilt():
    checks=0
    vals=[(".009",".18"),("3.9","-.23"),(".71",".99"),("1.8",".51")]
    for i in range(len(vals)):
        for j in range(i+1,len(vals)):
            a,c=map(mp.mpf,vals[i]); b,d=map(mp.mpf,vals[j])
            W,A=laws(a,c); Z,B=laws(b,d)
            base=convolve(W,Z)
            for u in map(mp.mpf,("-1.83","0",".81","1.19")):
                p,C=laws(a,c+a*u/2);q,D=laws(b,d+b*u/2)
                tilted=convolve(p,q)
                mgf=u*(c+d)+(a+b)*u*u/4+mp.log(C/A)+mp.log(D/B)
                for h in range(-6,8):
                    d0=mp.log(base[h])-mp.log(tilted[h])+u*h-mgf
                    assert abs(d0)<mp.mpf("1e-42")
                    checks+=1
    return checks


def central():
    checks=0
    for s,c in [(".001",".500001"),(".4",".19"),("1.9","-1.81"),("4.2",".504")]:
        s,c=mp.mpf(s),mp.mpf(c)
        for m in (-4,0,5):
            a,_=laws(s,c); b,_=laws(s,m-c)
            p=convolve(a,b)
            V=sum((x-m)**2*v for x,v in p.items())
            H=-sum(v*mp.log(v) for v in p.values())
            assert abs(sum(x*v for x,v in p.items())-m)<mp.mpf("1e-44")
            assert mp.log(p[m])>=-H-mp.mpf("1e-42")
            assert p[m]*mp.sqrt(2*mp.pi*mp.e*(V+1/mp.mpf(12)))>=1
            # Log-concavity at all represented interior entries, with margin
            # to avoid using finite end effects as an infinite result.
            ks=sorted(p)
            for k in ks[5:-5]:
                assert 2*mp.log(p[k])+mp.mpf("1e-40")>=mp.log(p[k-1])+mp.log(p[k+1])
                checks+=1
    return checks


def broad():
    checks=0
    for s1,s2 in [(12,13),(14,25),(20,24),(18,18)]:
        s1,s2=mp.mpf(s1),mp.mpf(s2)
        c,d=mp.mpf(".318"),mp.mpf("-.753")
        w,_=laws(s1,c,radius=105); v,_=laws(s2,d,radius=105)
        a=convolve(w,v); b,_=laws(s1+s2,c+d,radius=105)
        r=s1*s2/(s1+s2)
        eta=10*mp.exp(-mp.pi**2*r)
        for h in range(-30,31):
            assert abs(mp.log(a[h]/b[h]))<eta+mp.mpf("1e-43")
            checks+=1
    return checks


def bsearch(lo,hi,pred):
    a,b=lo-1,hi+1
    while b-a>1:
        m=(a+b)//2
        if pred(m): b=m
        else: a=m
    return b


def period_bin():
    checks=0
    for i in range(80):
        m=rng.randrange(3,149)
        # Exact concave input logs; may have arbitrarily many near-zero slopes.
        step=F(1,rng.randrange(100,10000))
        z=F(rng.randrange(-100,200),10)
        L=[-step*(F(k)-z)**2 for k in range(m)]
        delta=F(1,100)
        eta=delta/(m+1)
        noise=[F(rng.randrange(-250,251),1000)*eta for k in range(m)]
        a=bsearch(0,m-2,lambda j:L[j+1]+noise[j+1]<L[j]+noise[j])
        D=[l-eta*abs(j-a) for j,l in enumerate(L)]
        assert D[a]==max(D)
        assert all(abs(x-y)<=delta for x,y in zip(L,D))
        assert all(D[j]<=D[j+1] for j in range(a))
        assert all(D[j]>=D[j+1] for j in range(a,m-1))
        counts=defaultdict(int)
        a0=D[a]
        for lo,hi,left in [(0,a,True),(a+1,m-1,False)]:
            if lo>hi:continue
            d=(lambda j:a0-D[lo+hi-j]) if left else (lambda j:a0-D[j])
            lim=ceil(log2(128*m/float(delta)))
            M=min(ceil(lim/delta),ceil(d(hi)/delta))
            for j in range(M+1):
                u=bsearch(lo,hi,lambda k:d(k)>=j*delta)
                v=bsearch(lo,hi,lambda k:d(k)>=(j+1)*delta)
                counts[j]+=v-u
        p=lambda x:mp.exp(mp.mpf(x.numerator)/x.denominator)
        est=sum(n*p(-j*delta) for j,n in counts.items())
        real=sum(p(v-a0) for v in L)
        assert abs(mp.log(est/real))<mp.mpf(".025")
        checks+=1
    return checks



def forward():
    from itertools import product
    checks=0
    for q in (2,3,4,5,8):
        for signs in ((1,1,1),(-1,1,-1),(0,1,-1)):
            for di in range(4):
                t=[mp.mpf(x) for x in (".013",".57","5.7")]
                us=[mp.mpf(a)/7 for a in (di+1,di+2,di+3)]
                dig=[(x+di)%q for x in (0,1,3)]
                H=lambda z:sum(a*b for a,b in zip(signs,z))%q
                coords=[laws(s,-u,mp.pi**2) for s,u in zip(t,us)]
                sums=[]
                for p,Z in coords:
                    A=[mp.mpf("0") for j in range(q)]
                    for j,v in p.items(): A[j%q]+=v
                    sums.append(A)
                g=mp.fprod(mp.sqrt(mp.pi/s)*Z for s,(p,Z) in zip(t,coords))
                p=mp.mpf(0)
                for ks in product(range(q),repeat=3):
                    if H(ks)==H(dig):
                        p+=mp.fprod(A[k] for A,k in zip(sums,ks))
                # Average actual independent wrapped real-space densities
                # over the known checksum kernel, instead of using digits.
                direct=0
                for zz in product(range(q),repeat=3):
                    if H(zz)!=0:continue
                    vals=[]
                    for d,u,s,z in zip(dig,us,t,zz):
                        vals.append(q*mp.sqrt(mp.pi/s)*sum(
                            mp.exp(-mp.pi**2*(d+u-z+k*q)**2/s) for k in range(-18,19)))
                    direct+=mp.fprod(vals)/(q*q)
                assert abs(mp.log(direct/(q*g*p)))<mp.mpf("1e-42")
                checks+=1
    return checks

if __name__=="__main__":
    mp.mp.dps=48
    print("PASS tilt / central ranks / broad ratios / periodic bins / forward grids =",
          tilt(),central(),broad(),period_bin(),forward())
