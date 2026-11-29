#!/usr/bin/env python3
"""Small exact checks for hierarchical spherical Gaussian geometry.

This program checks finite rational identities, not Gaussian sampling
on any observations. No implementation parameters are accepted.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, prod


def prime_logs(p):
    for g in range(2,p):
        vals=[pow(g,i,p) for i in range(p-1)]
        if len(set(vals))==p-1:
            return {x:i for i,x in enumerate(vals)}
    raise AssertionError(p)


def test_tame(ps,d,inc,level):
    M=prod(ps)
    logs=[prime_logs(p) for p in ps]
    groups=[[] for _ in range(d)]
    for a in range(1,M):
        if gcd(a,M)!=1:
            continue
        u=sum(j*L[a%p] for j,p,L in zip(inc,ps,logs))%d
        groups[u].append(a)
    h=len(groups[0])
    assert h and len(set(map(len,groups)))==1
    H=[d//level**k for k in range(d.bit_length()+1)
       if level**k<=d]
    assert H[-1]==1
    size=[d//s for s in H]
    inertia=[d//gcd(d,v) for v in inc]
    eig=[1]+[prod(p for p,o in zip(ps,inertia) if o>=s) for s in H[:-1]]
    for i,j in product(range(d),repeat=2):
        b=sum(prod(p-1 if (a-b)%p==0 else -1 for p in ps)
              for a in groups[i] for b in groups[j])
        proj=[F((i-j)%t==0,s) for t,s in zip(size,H)]
        pred=proj[0]+sum(v*(r1-r0) for v,r1,r0 in zip(eig[1:],proj[1:],proj))
        assert F(b,h)==pred
    return d*d


def test_energy(rad,c,x,lam):
    d=prod(rad)
    v=[F(i)-j for i,j in zip(x,c)]
    level_sizes=[d//prod(rad[:j]) for j in range(len(rad)+1)]
    norms=[]
    for n in level_sizes:
        norms.append(sum(sum(v[k:k+n])**2/n for k in range(0,d,n)))
    expected=lam[0]*norms[0]+sum(lam[j]*(norms[j]-norms[j-1])
                                for j in range(1,len(norms)))
    def details(start,j):
        if j==len(rad):
            return 0
        n=level_sizes[j]
        s=level_sizes[j+1]
        S=sum(v[start:start+n])
        u=[sum(v[k:k+s]) for k in range(start,start+n,s)]
        return lam[j+1]/s*sum((a-S/rad[j])**2 for a in u)+sum(
            details(k,j+1) for k in range(start,start+n,s))
    actual=lam[0]*sum(v)**2/d+details(0,0)
    assert expected==actual
    # An integer shift of all leaf coordinates leaves every detail energy.
    t=[z+7 for z in v]
    v=t
    assert lam[0]*sum(v)**2/d+details(0,0)-actual==(
        lam[0]*(sum(v)**2-(sum(v)-7*d)**2)/d)


def finite_narrow_and_wide():
    ct=0
    for s in range(1,7):
        for r in range(2,5):
            factors=[[F(1+(j+i)%5,1+(2*j+i)%7) for j in range(s)]
                     for i in range(r)]
            tmp=[F(1)]+[F(0)]*(s-1)
            for a in factors:
                tmp=[sum(tmp[(i-j)%s]*a[j] for j in range(s)) for i in range(s)]
            brute=[F(0)]*s
            for u in product(range(s),repeat=r):
                brute[sum(u)%s]+=prod(a[z] for a,z in zip(factors,u))
            assert tmp==brute
            # Use formal Gaussian weights indexed by exact squared energy.
            # Enumerate a finite allowed window in two different orders.
            c=[F(i-2,3) for i in range(r)]
            obs=[range(-2+(i%2),3-(i%2)) for i in range(r)]
            a0={(0,F(0)):F(1)}
            for idx,window in enumerate(obs):
                out=Counter()
                for (sz,energy),coef in a0.items():
                    for z in window:
                        out[sz+z,energy+(z-c[idx])**2]+=coef*factors[idx][z%s]
                a0=out
            out=Counter()
            for z in product(*obs):
                out[sum(z),sum((u-v)**2 for u,v in zip(z,c))]+=prod(
                    w[t%s] for w,t in zip(factors,z))
            assert a0==out
            ct+=1
    return ct


def tail_shifts():
    ct=0
    for s,r in product(range(1,12),range(2,13)):
        for T in (4*r*s,5*r*s+1,64*r*s+7):
            for sign in (1,-1):
                # Balanced rational deviations, in the situation reached
                # when one of the r coordinates strays far from its center.
                x=[F(sign*T)]+[F(-sign*T,r-1)]*(r-1)
                u=s*(T//(2*r*s))
                y=x.copy()
                y[0]-=sign*u
                y[1]+=sign*u
                assert sum(y)==sum(x) and (y[0]-x[0])%s==(y[1]-x[1])%s==0
                assert abs(y[1])<=abs(x[1])
                assert sum(z*z for z in x)-sum(z*z for z in y)>=F(T*T,4*r)
                ct+=1
    return ct


def test_wild(p,a,h):
    e=p**(a-1)
    q=e*p
    HH=[u for u in range(1,q) if pow(u,h,q)==1]
    assert len(HH)==h
    unused=set(range(1,e))
    A=[]
    while unused:
        j=min(unused)
        O={u*j%e for u in HH}
        assert len(O)==h
        unused-=O
        A.append([[(j+e*k)*u%q for u in HH] for k in range(1,p)])
    D=[]
    unused=set(range(1,p))
    while unused:
        k=min(unused)
        O={u*k%p for u in HH}
        assert len(O)==h
        unused-=O
        D.append([e*j for j in O])
    A=[D]+A
    def ram(x,y):
        t=(x-y)%q
        return 0 if t%e else (-e if t else e*(p-1))
    ct=0
    for u,B in enumerate(A):
        for v,C in enumerate(A):
            for i,x in enumerate(B):
                for j,y in enumerate(C):
                    actual=F(sum(ram(k,l) for k,l in product(x,y)),h)
                    pred=e*(p*(i==j)-(h if u==0 else 1)) if u==v else 0
                    assert actual==pred
                    ct+=1
    return ct


if __name__=="__main__":
    ct=sum(test_tame(*x) for x in (
        ((5,),4,(1,),2),
        ((5,13),4,(2,1),2),
        ((7,19),9,(3,1),3),
        ((17,41),8,(2,1),2)))
    print("PASS tame Gaussian-period Gram entries:",ct)
    ct=0
    for r in ((2,3),(3,2),(2,2,2),(4,)):
        d=prod(r)
        for f in (F(3),F(1,3),F(100),F(1,100)):
            for v in range(15):
                c=[F((k*v)%17,7) for k in range(d)]
                x=[((7*k*v)%13)-6 for k in range(d)]
                lam=[f**j for j in range(len(r)+1)]
                test_energy(r,c,x,lam)
                ct+=1
    print("PASS hierarchical energy / exact convolutions / tails:",
          ct,finite_narrow_and_wide(),tail_shifts())
    print("PASS wild prime-power fixed-basis Gram entries:",
          sum(test_wild(*t) for t in ((3,2,2),(3,3,2),(5,2,2),(5,2,4))))
