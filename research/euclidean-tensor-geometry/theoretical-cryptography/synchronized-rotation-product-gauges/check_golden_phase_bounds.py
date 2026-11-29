#!/usr/bin/env python3
"""Exact golden-phase arithmetic and sharp logarithmic configurations."""
from fractions import Fraction as Q
from random import Random


class F:
    def __init__(self,a=0,b=0):
        self.a,self.b=Q(a),Q(b)
    @staticmethod
    def lift(x):
        return x if isinstance(x,F) else F(x)
    def __add__(self,y):
        y=F.lift(y)
        return F(self.a+y.a,self.b+y.b)
    def __neg__(self):
        return F(-self.a,-self.b)
    def __sub__(self,y):
        return self+-F.lift(y)
    def __mul__(self,y):
        y=F.lift(y)
        return F(self.a*y.a+5*self.b*y.b,self.a*y.b+self.b*y.a)
    def __truediv__(self,y):
        y=F.lift(y)
        m=y.a*y.a-5*y.b*y.b
        assert m
        return self*F(y.a/m,-y.b/m)
    def __pow__(self,e):
        if e<0:
            return (F(1)/self)**(-e)
        ans=F(1)
        for _ in range(e):
            ans=ans*self
        return ans
    def __eq__(self,y):
        y=F.lift(y)
        return self.a==y.a and self.b==y.b
    def sign(self):
        a,b=self.a,self.b
        if a>=0 and b>=0:
            return bool(a or b)
        if a<=0 and b<=0:
            return -bool(a or b)
        larger=a*a>5*b*b
        return (1 if a>0 else -1) if larger else (1 if b>0 else -1)
    def __lt__(self,y):
        return (self-y).sign()<0
    def __le__(self,y):
        return (self-y).sign()<=0


PHI=F(Q(1,2),Q(1,2))


def phase_of_m(m):
    x=F(1)+F(m-1)/PHI
    while not x<PHI:
        x=x/PHI
    assert F(1)<=x<PHI
    return x


def extrema(phases):
    lo,hi=[],[]
    for r in phases:
        x=y=F(1)
        for s in phases:
            u=r/s
            if r<s:
                u=u*PHI
            x=x*u
            y=y*u*(PHI if r==s else F(1))
        lo.append(x); hi.append(y)
    return min(lo),max(hi)


def exact_log_samples(t):
    gaps=[t[i+1]-t[i] for i in range(len(t)-1)]+[1+t[0]-t[-1]]
    ranges=[]
    D=len(t)
    for a,g in zip(t,gaps):
        if g:
            start=sum((a-b)%1 for b in t)
            end=start+D*g
            ranges.append((start,end,g))
    L=min(a for a,_,_ in ranges)
    H=max(b for _,b,_ in ranges)
    mean=sum((a+b)*g/2 for a,b,g in ranges)
    sq=sum(g*g for g in gaps)
    assert mean==Q(D,2)
    assert L <= mean-D*sq/2 <= Q(D-1,2)
    assert H >= mean+D*sq/2 >= Q(D+1,2)
    if L==Q(D-1,2) or H==Q(D+1,2):
        assert all(g==Q(1,D) for g in gaps)
    return L,H


def main():
    rng=Random(193833)
    rng_count=eq_count=phase_panels=bounds=0
    for d in range(2,11):
        for j in range(81):
            if j==0:
                t=[Q(i,d) for i in range(d)]
            else:
                t=sorted(Q(rng.randrange(45),45) for _ in range(d))
            a,b=exact_log_samples(t)
            if j==0:
                assert a==Q(d-1,2) and b==Q(d+1,2)
                eq_count+=1
            rng_count+=1
        for _ in range(75):
            roster=[phase_of_m(rng.randrange(1,3000)) for _ in range(d)]
            a,b=extrema(roster)
            assert a*a<PHI**(d-1) # no equal phase spacing in Q(sqrt(5))
            assert PHI**(d+1)<b*b
            assert F(1)<=a and b<=PHI**d
            bounds+=4
            phase_panels+=1

    r=phase_of_m(3)
    exact=PHI**2/F(0,1)
    assert r==F(0,1)/PHI
    a,b=extrema([F(1),r])
    assert a==exact and b==PHI**2/exact
    assert extrema([F(1),phase_of_m(2)])==(F(1),PHI**2)

    count_dense=0
    for n in range(4,11):
        low,high=PHI**n,PHI**(n+1)
        sample=[]
        for m in range(1,1000):
            c=F(1)+F(m-1)/PHI
            if low<=c<high:
                sample.append(c/low)
        assert sample
        z=[F(1)]+sample+[PHI]
        assert all(z[i+1]-z[i]<=F(1)/PHI**(n+1)
                   for i in range(len(z)-1))
        count_dense+=len(sample)

    print(f"Exact logarithmic panels / equally spaced panels: {rng_count} / {eq_count}")
    print(f"Quadratic phase lists / strict bounds / dense clock sample points: {phase_panels} / {bounds} / {count_dense}")
    print("PASS explicit nonproduct golden pair")


if __name__=="__main__":
    main()
