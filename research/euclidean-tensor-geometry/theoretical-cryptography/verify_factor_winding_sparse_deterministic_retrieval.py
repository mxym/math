#!/usr/bin/env python3
"""Exact lift-ring tests for mixed sparse Fourier retrieval."""
from fractions import Fraction as F
from itertools import product,combinations
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O")

P={1:(1,1),2:(1,1,1),3:(1,1,0,1),4:(1,1,0,0,1),5:(1,0,1,0,0,1)}
roots=((1,0),(0,1),(-1,0),(0,-1))
zero=(0,0)


def add(a,b):
    return a[0]+b[0],a[1]+b[1]


def scale(a,t):
    return t*a[0],t*a[1]


def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def norm(a):
    return a[0]**2+a[1]**2


def acc(xs):
    z=zero
    for x in xs:
        z=add(z,x)
    return z


def rm(a,b):
    d=len(a)
    c=[0]*(2*d-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            c[i+j]+=u*v
    for k in range(len(c)-1,d-1,-1):
        for j,b in enumerate(P[d][:-1]):
            c[k-d+j]-=c[k]*b
    return tuple(x%4 for x in c[:d])


def powtab(d,n):
    I=(1,)+(0,)*(d-1)
    for v in product((0,1),repeat=d):
        p=[I]
        for _ in range(n-1):
            p.append(rm(p[-1],v))
        yield p


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def H(a,p,mod):
    return tuple(sum(x*y*4//m for x,y,m in zip(a,g,mod))%4 for g in zip(*p))


def g(u,p,mod):
    return tuple(dot(u,q)%m for q,m in zip(p,mod))


def char(a,x,mod):
    return roots[sum(i*j*4//m for i,j,m in zip(a,x,mod))%4]


def compute_buckets(c,p,mod,via_points):
    d=len(p[0])
    n=len(mod)
    R=list(product(range(4),repeat=d))
    if via_points:
        b=lambda x:acc(mul(y,char(a,x,mod)) for a,y in c.items())
        points=[g(u,p,mod) for u in R]
        vals=[[b(x if j==n else x[:j]+((x[j]+1)%mod[j],)+x[j+1:]) for x in points]
              for j in range(n+1)]
        return {r:tuple(scale(acc(mul(y,roots[-dot(u,r)%4]) for u,y in zip(R,V)),F(1,len(R)))
                        for V in vals) for r in R}
    out={}
    for a,y in c.items():
        c0=H(a,p,mod)
        A=out.setdefault(c0,[zero]*(n+1))
        for j in range(n):
            A[j]=add(A[j],mul(y,roots[(a[j]*4//mod[j])%4]))
        A[n]=add(A[n],y)
    return {r:tuple(out.get(r,[zero]*(n+1))) for r in R}


def which(b0,bj,m,approx):
    choices=[(norm(add(bj,scale(mul(b0,roots[(v*4//m)%4]),-1))),v) for v in range(m)]
    dist,x=min(choices)
    return x if approx or dist==0 else None


def guesses(p,V,mod,approx):
    out=set()
    for r,B in V.items():
        if B[-1]==zero:
            continue
        a=tuple(which(B[-1],B[j],m,approx) for j,m in enumerate(mod))
        if None not in a and H(a,p,mod)==r:
            out.add(a)
    return out


cases=0
mod=(2,4,4)
U=list(product(*(range(m) for m in mod)))
for d in (1,2,3,4,5):
    p=list(powtab(d,len(mod)))
    for a,b in combinations(U,2):
        assert sum(H(a,v,mod)==H(b,v,mod) for v in p)<=len(mod)-1
        cases+=1
    # Check the physical dual map, including the cyclic carries.
    for v in p[:5]:
        for u in product(range(4),repeat=d):
            x=g(u,v,mod)
            for a in U[:7]:
                assert char(a,x,mod)==roots[dot(u,H(a,v,mod))%4]

rng=Random(20261129)
for rep in range(36):
    D=rng.sample(U,rng.randrange(1,5))
    # Include coefficients far below any fixed absolute coefficient threshold.
    c={a:mul(roots[rng.randrange(4)],(F(rng.randrange(1,4),1<<rng.choice((2,150))),0)) for a in D}
    d=2 if len(D)<3 else 3
    p=list(powtab(d,len(mod)))
    out=set()
    for i,v in enumerate(p):
        algebra=compute_buckets(c,v,mod,False)
        if i==rep%len(p):
            direct=compute_buckets(c,v,mod,True)
            assert direct==algebra
        out|=guesses(v,algebra,mod,False)
    assert set(D)<=out
    r=1
    while 2**r<=(len(out)-1)*(len(mod)-1):
        r+=1
    q=list(powtab(r,len(mod)))
    for a in out:
        v=next(v for v in q if all(H(a,v,mod)!=H(x,v,mod) for x in out if x!=a))
        ra=H(a,v,mod)
        assert acc(y for x,y in c.items() if H(x,v,mod)==ra)==c.get(a,zero)

for rep in range(90):
    D=rng.sample(U,3)
    rest=[a for a in U if a not in D]
    c={a:mul(roots[rng.randrange(4)],(F(rng.randrange(3,6),8),0)) for a in D}
    c.update({a:mul(roots[rng.randrange(4)],(F(1,192),0)) for a in rest})
    assert sum(abs(x)+abs(y) for a,(x,y) in c.items() if a not in D)==F(len(rest),192)
    out=set()
    for v in powtab(4,len(mod)):
        out|=guesses(v,compute_buckets(c,v,mod,False),mod,True)
    assert set(D)<=out

print(cases,"root-collision checks; 36 exact and 90 tail retrieval tables; PASS")
