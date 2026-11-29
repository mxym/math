#!/usr/bin/env python3
"""Validate small quotient/collision and scalar-entropy identities, not inference."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm
from random import Random

import mpmath as mp

rng=Random(8062123)


def ring(q,n):
    R=list(product(range(q),repeat=n))
    def add(a,b):
        return tuple((x+y)%q for x,y in zip(a,b))
    def diff(a,b):
        return tuple((x-y)%q for x,y in zip(a,b))
    def mul(a,b):
        return tuple(sum(a[i]*b[(j-i)%n]*(1 if i<=j else -1)
                         for i in range(n))%q for j in range(n))
    return R,add,diff,mul


def algebra(q,n):
    R,add,diff,mul=ring(q,n)
    ideals={a:frozenset(mul(a,b) for b in R) for a in R}
    coords={frozenset(x for x in R if all(v%d==0 for v in x))
            for d in range(1,q+1) if q%d==0}
    union=set(ideals.values())
    for I in union:
        H=I
        proj=[]
        eq=True
        for j in range(n):
            d=next(a for a in range(1,q+1)
                   if tuple((a%q)*int(i==j) for i in range(n)) in H)
            eq=eq and tuple((d%q)*int(i==j) for i in range(n)) in I
            proj.append(d)
            H=frozenset(add(x,tuple(a*int(i==j) for i in range(n)))
                        for x in H for a in range(d))
        assert len(H)==len(R)
        assert eq==(I in coords)
        assert all(d==proj[0] for d in proj) if eq else True
    count=0
    for _ in range(500):
        s1,s2,w1,w2=rng.choices(R,k=4)
        v=diff(s1,s2)
        w=diff(w2,w1)
        I=ideals[v]
        obs=F(sum(add(mul(a,s1),w1)==add(mul(a,s2),w2) for a in R),len(R))
        assert obs==(F(1,len(I)) if w in I else 0)
        count+=1
    return len(union),count


def theta(t,x):
    return mp.jtheta(3,mp.pi*x,mp.exp(-t))


def rectangles(q,t):
    ds=[d for d in range(2,q+1) if q%d==0]
    count=0
    for d,e in combinations(ds,2):
        if e%d==0:
            continue
        g=gcd(d,e)
        a,b=d//g,e//g
        assert gcd(a,b)==1 and min(a,b)>1
        m=lcm(d,e)
        assert m==a*b*g
        f=lambda x:mp.log(theta(t*(q//m)**2,x))
        vals=[abs(f(u/m)+f(u/m+mp.mpf(1)/a+mp.mpf(1)/b)
                  -f(u/m+mp.mpf(1)/a)-f(u/m+mp.mpf(1)/b))
              for u in map(mp.mpf,(".03",".17",".37",".81"))]
        assert max(vals)>mp.mpf("1e-45"),(q,d,e)
        for s in range(a*b):
            assert s%b==(s+b)%b and s%a==(s+a)%a
            assert s%a!=(s+b)%a and s%b!=(s+a)%b
        count+=1
    for i,d in enumerate(ds):
        # Fundamental frequency q/d is not in any smaller divisor's spectrum.
        assert (q//d)%q!=0 and all(q//e>q//d for e in ds[:i])
    return count,len(ds)


def active_example():
    q,p,L=9,3,2
    t=mp.mpf(".65")
    def D(s):
        return -mp.quad(lambda x:theta(s,x)*mp.log(theta(s,x)),
                        [0,mp.mpf(".5"),1])
    Cp=D(q*q*t)-D(p*p*t)
    Cq=D(q*q*t)-D(t)
    assert 0<L*Cp<mp.log(p) and 0<L*(Cq-Cp)<mp.log(p)
    ent=lambda P:-sum(a*mp.log(a) for a in P if a)
    def build(H):
        f=lambda a:[a]+[(1-a)/(p-1)]*(p-1)
        lo,hi=mp.mpf(1)/p,mp.mpf(1)
        for _ in range(170):
            mid=(lo+hi)/2
            if ent(f(mid))>H:
                lo=mid
            else:
                hi=mid
        return f((lo+hi)/2)
    V=build(L*Cp)
    W=build(L*(Cq-Cp))
    nu=[v*w for w in W for v in V]
    assert min(nu)>0
    resid=[sum(nu[j] for j in range(r,q,p)) for r in range(p)]
    assert abs(ent(resid)-L*Cp)<mp.mpf("1e-45")
    assert abs(ent(nu)-L*Cq)<mp.mpf("1e-45")


if __name__=="__main__":
    mp.mp.dps=60
    parts=[algebra(q,n) for q,n in [(3,1),(5,1),(9,1),(3,2),(5,2),(9,2),(15,2)]]
    align=[rectangles(q,mp.mpf(".37")) for q in (9,15,27,45,63,105)]
    active_example()
    print("PASS ideals/collision =",*(sum(a) for a in zip(*parts)),
          "; rectangles/frequencies =",*(sum(a) for a in zip(*align)),
          "; two active nested divisors")
