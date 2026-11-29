#!/usr/bin/env python3
"""Exact checks for FactorWeakIsingField.md."""
from fractions import Fraction as F
from math import isqrt
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Run with ordinary Python, not -O.")

ZE=(0,0,0,0)
ON=(1,0,0,0)
def zadd(a,b):return tuple(x+y for x,y in zip(a,b))
def zmulz(a,k):
    v=[0]*4
    for j,x in enumerate(a):
        l=(j+k)%8
        v[l%4]+=x if l<4 else -x
    return tuple(v)
def dot(x,y):return (x&y).bit_count()&1
def hp(a,b,s=0):return (a,b,((a&b).bit_count()+2*s)%4)
def trans(p): return (p[0],p[1],(p[2]+2*dot(p[0],p[1]))%4)
def join(p,q,n):
    return (p[0]^(q[0]<<n),p[1]^(q[1]<<n),(p[2]+q[2])%4)
I=(0,0,0)
def act(v,p,s=0):
    return {w^p[0]:zmulz(x,2*p[2]+4*dot(w,p[1])+s) for w,x in v.items()}
def add(v,w):
    d=v.copy()
    for i,a in w.items():
        b=zadd(a,d.get(i,ZE))
        if b==ZE:d.pop(i,None)
        else:d[i]=b
    return d
def phase(v,k):return {i:zmulz(a,k) for i,a in v.items()}
def scale(v,k):return {i:tuple(k*u for u in a) for i,a in v.items()}
def proj(v,p,k):return add(v,act(v,p,k))
def compare(v,d,w,e):
    return scale(v,1<<max(0,e-d))==scale(w,1<<max(0,d-e))


def zscale(a,b):return tuple(x*b for x in a)
def zsum(a):
    c=ZE
    for b in a:c=zadd(c,b)
    return c
def e_sq(a):
    assert not a[1] and not a[3]
    return a[0]**2+a[2]**2
def vscale(v,k):return {i:zscale(a,k) for i,a in v.items() if k and a!=ZE}
def abs_ceil(x,b=30):
    if not x:return F(0)
    N=(x.numerator<<(2*b))//x.denominator
    r=isqrt(N)
    return F(r if r*r*x.denominator==x.numerator<<(2*b) else r+1,1<<b)
def norm1up(v):return sum(abs_ceil(e_sq(a)) for a in v.values())
def norm2(v):return sum(e_sq(a) for a in v.values())
def norminf(v):return max([0]+[e_sq(a) for a in v.values()])
def cutoff(v,tau):return {i:a for i,a in v.items() if e_sq(a)>=tau**2}
def sub(v,w):return add(v,vscale(w,-1))
def rot(v,p,c,s):return add(vscale(v,c),vscale(act(v,p,2),s))
def pair(theta):
    return (1-theta*theta)/(1+theta*theta),2*theta/(1+theta*theta)
def down(x,den):
    return (1 if x>=0 else -1)*F(abs(x)*den//1,den)

rng=Random(865272)
tot=[0]*8
for _ in range(100):
    q=rng.randrange(1,6);m=rng.randrange(2,13)
    v=w=w2=u=z={0:ON}
    LAM=1;tau=F(rng.randrange(1,5),64);den=1<<14
    S=G=F(0);T1=T4=F(0)
    for j in range(1,m+1):
        p=hp(rng.randrange(1<<q),rng.randrange(1<<q),rng.randrange(2))
        t=F(rng.randrange(-5,6),13)
        c,s=pair(t)
        lam=abs(c)+abs(s) if p[0] else 1
        c0,s0=c/lam,s/lam
        LAM*=lam
        if not p[0]:tot[6]+=1
        v=rot(v,p,c0,s0)
        wu=rot(w,p,c0,s0)
        w=cutoff(wu,tau)
        w2=cutoff(rot(w2,p,down(c0,den),down(s0,den)),tau)
        es=sub(v,w);e2=sub(v,w2)
        assert norminf(es)<=(j*tau)**2
        assert norminf(e2)<=(2*j*tau)**2
        assert norm2(es)<=2*j*tau
        assert norm2(e2)<=4*j*tau
        assert norm1up(v)<=1+F(len(v),1<<30)
        assert len(w)*tau<=1 and len(w2)*tau<=1
        tot[0]+=1
        tot[1]+=len(wu)-len(w)
        # Actual-prefix proof, independent of normalizing by any L1 factor.
        u=rot(u,p,c,s)
        a,b=pair(t+F(1,1<<13))
        ub=rot(z,p,a,b)
        ego=norm2(sub(u,ub))
        z=cutoff(ub,tau)
        en=norm2(sub(u,z))
        Ui=norm1up(u);S+=Ui
        gamma=abs_ceil((c-a)**2+(s-b)**2);G+=gamma
        assert en<=ego+2*tau*Ui
        assert en<=(G+abs_ceil(2*tau*S))**2
        assert len(z)<=2*Ui/tau + 4*ego/tau**2
        for K in (1,4):
            tail=sum(sorted((e_sq(x) for x in u.values()),reverse=True)[K:])
            assert en<=ego+2*tau*isqrt(K)+tail
            tot[2]+=1
        assert sub(u,vscale(v,LAM))=={}
        # Stabilizer endpoint |+> with an arbitrary linear phase.
        a0=rng.randrange(1<<q)
        h=zsum(zmulz(x,4*dot(i,a0)) for i,x in es.items())
        assert e_sq(h)<=norm2(es)*(1<<q)
        tot[3]+=1
    assert norm2(sub(u,vscale(w,LAM)))<=2*m*tau*LAM*LAM

# Repeated exact cancellations: all actual prefixes use at most 2 entries,
# although the product of individual absolute row sums grows exponentially.
p=hp(1,0);x={0:ON};L=F(1)
for i in range(100):
    c,s=F(12,13),F(5,13)*((-1)**i)
    x=rot(x,p,c,s);L*=abs(c)+abs(s)
    assert len(x)<=2
assert x=={0:ON} and L>10000
tot[4]=100

# Shrinking root alphabet: inverse field shifts and programmed columns have
# width divisible by the same root order at every hard power-of-two size.
for b in range(1,16):
    for a in range(b):
        for u in range(8,45):
            mexp=3+(a*u)//b
            if mexp>u:continue
            N,M=1<<u,1<<mexp
            H=rng.randrange(16);E=rng.randrange(16)
            rawD=[rng.randrange(1,8) for _ in range(rng.randrange(12))]
            cols=M*(1+H+E)+(M//8)*sum(d+(8-d) for d in rawD)
            assert N%M==cols%M==0
            if N>=cols:assert (N-cols)//M*M==N-cols
            tot[5]+=1

# One use of the cutoff can actually *increase* squared error. The bound
# is additive, not based on a false claim of nonexpansive hard thresholding.
u={0:(F(2,5),0,0,0)}
w={0:(F(1,10),0,0,0)}
t=F(1,8)
assert norm2(sub(u,cutoff(w,t)))>norm2(sub(u,w))
assert min(tot[:7])>0
print("contractive updates / actual omissions / prefix tail tests / stabilizer reads / cancellation / width / diagonal:",
      *tot[:7])
print("PASS")
