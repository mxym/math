#!/usr/bin/env python3
"""Apéry phase lifts versus exact forward-prefix local rules on a circle."""
from fractions import Fraction as F
from math import isqrt
from itertools import product
from random import Random

def mod(x): return x%1
def pair_add(x,y): return tuple(a+b for a,b in zip(x,y))
def pair_sub(x,y): return tuple(a-b for a,b in zip(x,y))
def lift(g,q,t,m):
    n,a=g
    return F(n,q),F(a,m)-F(n*t,q*m)
def coords(g,q,t,m):
    n,a=g; k,r=divmod(n,q)
    return (r,(a-k*t)%m),k
def ap(M,q,t,m):
    return {c:next(k for k in range(20) if M(c[0]+k*q,(c[1]+k*t)%m))
            for c in product(range(q),range(m))}
def check(M,q,t,m,L):
    assert M(q,t) and M(0,0)
    A=ap(M,q,t,m)
    phases=[tuple(-x for x in lift((r+k*q,(a+k*t)%m),q,t,m)) for (r,a),k in A.items()]
    assert len({(x%1,y%1) for x,y in phases})==q*m
    D=10**9; alpha=F(isqrt(2*D*D)-D,4*D)
    def ev(x):return mod(alpha*x[0]+x[1])
    predicted=windows=chambers=words=0
    for n,a in product(range(-2,9),range(m)):
        beta=lift((n,a),q,t,m)
        def seq(x,R):
            return tuple(int(mod(x-ev(p)+j*alpha)>=1-alpha)
                         for j in range(R+1) for p in phases)
        good=M(n,a)
        # Independent Apéry transitions across every class.
        test=True; h0=0
        for (r,b),k in A.items():
            c,l=coords((r+(k*q)+n,(b+k*t+a)%m),q,t,m)
            test &= l>=A[c]
            if l>=A[c]: h0=max(h0,l-A[c])
        assert test==good
        R=max(h0+1,L)
        src=[pair_sub(p,(j,0)) for p in phases for j in range(R+2)]
        ta=[pair_sub(pair_sub(p,beta),(j,0)) for p in phases for j in (0,1)]
        C={}
        for p in src+ta:
            y=ev(p); key=(p[0],p[1]%1)
            if y in C: assert C[y]==key
            C[y]=key
        cut=sorted(C)
        gaps=[b-a for a,b in zip(cut,cut[1:]+[cut[0]+1])]
        assert min(gaps)>2*max(abs(p[0]) for p in src+ta)*F(1,4*D)
        tags={}
        for x,y in zip(cut,cut[1:]+[cut[0]+1]):
            x=(x+y)/2
            k=seq(x,R); o=seq(x+ev(beta),0)
            tags.setdefault(k,set()).add(o)
        yes=all(len(a)==1 for a in tags.values())
        assert yes==good,(q,t,m,n,a,R,good)
        predicted+=yes;windows+=1;chambers+=len(cut);words+=len(tags)
    return len(A),predicted,windows,chambers,words

def main():
    panels=[(lambda n,a: n>=0 and n in (0,3,5,6) or n>=8,3,0,1,8),
            (lambda n,a: n in (0,2) or n>=4,5,0,1,4),
            (lambda n,a: n>=2 or n==0 and a==0 or n==1 and a==1,2,1,2,3),
            (lambda n,a: n>=1 or n==0 and a%2==0,3,3,4,3),
            (lambda n,a: n>=0,1,0,1,2)]
    rng=Random(631)
    for _ in range(8):
        m=rng.randrange(1,5); d=rng.choice([q for q in range(1,m+1) if m%q==0])
        P={j for j in range(d) if rng.randrange(2)}
        M=lambda n,a,d=d,P=P: n>=2 or n==0 and a%d==0 or n==1 and a%d in P
        panels.append((M,rng.randrange(2,5),rng.randrange(m),m,2))
    out=[0]*5
    for x in panels:
        z=check(*x)
        out=[a+b for a,b in zip(z,out)]
    print("one-sided panels/Apéry phases/allowed translations/windows/chambers/words="
          +"/".join(map(str,[len(panels)]+out)))
if __name__=="__main__":main()
