#!/usr/bin/env python3
"""Verify Frobenius orbits and the least-common-multiple obstruction."""
from math import comb, isqrt, lcm
from random import Random

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))

def factors(m):
    ans=set();d=2
    while d*d<=m:
        if m%d==0:
            ans.add(d)
            while m%d==0:m//=d
        d+=1
    if m>1:ans.add(m)
    return ans

def frobenius_panels(p,g,d):
    def mul(a,b):
        c=[0]*d
        for i,x in enumerate(a):
            if not x:continue
            for j,y in enumerate(b):
                if not y:continue
                if i+j>=d:c[i+j-d]=(c[i+j-d]+x*y*g)%p
                else:c[i+j]=(c[i+j]+x*y)%p
        return tuple(c)
    def exp(a,h):
        z=(1,)+(0,)*(d-1)
        while h:
            if h&1:z=mul(z,a)
            a=mul(a,a);h//=2
        return z
    root=(g,) if d==1 else (0,1)+(0,)*(d-2)
    x=root
    for f in range(1,2*d+4):
        x=exp(x,p)
        assert (x==root)==(f%d==0), (p,d,f)
    return 2*d+3

rng=Random(70132)
orbit_steps=0;instances=0;chain_cases=0;selected=[]
for n in (1,2,3,4):
    lev=1<<n
    m=lcm(*range(1,lev+1))
    p=next(1+k*m for k in range(1,10000) if prime(1+k*m))
    ps=factors(p-1)
    g=next(a for a in range(1,p) if all(pow(a,(p-1)//ell,p)!=1 for ell in ps))
    selected.append(p)
    for d in range(1,lev+1):
        orbit_steps+=frobenius_panels(p,g,d)
        instances+=1
        for _ in range(10):
            x=rng.randrange(p)
            a=x;steps=0
            for bit in bin(d)[3:]:
                a=a*a%p;steps+=1
                if bit=="1":a=a*x%p;steps+=1
            assert steps<=2*n and a==pow(x,d,p)
            chain_cases+=1
print("prime-scale panels / quadratic systems / Frobenius steps / chains:",
      selected,instances,orbit_steps,chain_cases)

count=0
for d in range(1,125):
    M=lcm(*range(1,d+1))
    for i in range(d+1):
        assert M%comb(d,i)==0
        count+=1
    assert M*(d+1)>=2**d
print("elementary lcm/binomial divisibility checks:",count)
