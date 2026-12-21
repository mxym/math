#!/usr/bin/env python3
"""Exact checks of the first-crossing expansion and two-point sampling rules."""
from fractions import Fraction as Q
from itertools import combinations
from math import gcd, isqrt, prod

from finite import require


def elementary_cutoffs():
    ps=(2,3,5,7,11,13,17)
    checks=0
    for k in range(len(ps)+1):
        for s in combinations(ps,k):
            def descend(start,d,sign):
                if d>D:
                    return 0,sign*int(start==len(s)),[d]
                short,rest,prefix=sign,0,[]
                for j in range(start,len(s)):
                    x,y,z=descend(j+1,d*s[j],-sign)
                    short+=x
                    rest+=y
                    prefix.extend(z)
                return short,rest,prefix
            divs={prod(t):(-1)**j for j in range(len(s)+1) for t in combinations(s,j)}
            for D in (1,4,10,39,53,57,154,300,1000,12345):
                a,b,ts=descend(0,1,1)
                require(a==sum(v for d,v in divs.items() if d<=D),("cut",D,s))
                require(a+b==int(not s),("remainder",D,s))
                require(len(ts)==len(set(ts)) and all(D<t<=D*ps[-1] for t in ts),
                        ("prefix",D,s))
                checks+=1
    print("ordered prime cutoffs PASS",checks)


def sample():
    # Toy z=7 and constant probability scale 1/6.
    # Only the exact support and coupling implications are tested.
    W=2*3*5*7
    nmax=600
    prime=[False]*2+[all(x%p for p in range(2,isqrt(x)+1)) for x in range(2,nmax+1)]
    lam=[1]*(nmax+1)
    for p in range(2,nmax+1):
        if prime[p]:
            for n in range(p,nmax+1,p):
                lam[n]=-lam[n//p]
    for n in range(2,nmax+1):
        require(all(lam[n]==lam[d]*lam[n//d] for d in range(2,n+1) if n%d==0),"Liouville")
    rows=changed=0
    for N in range(60,nmax+1,2):
        def prob(x,alpha):
            y=N-x
            if x==y:
                return Q(0)
            if gcd(y,W)>1:
                return Q(prime[x] and not prime[y])
            return Q(1+alpha*lam[y],6) if x*x>N and gcd(x,W)==1 else Q(0)
        for x in range(2,N-1):
            y=N-x
            p,p1=prob(x,1),prob(x,0)
            require(0<=p<=1 and p+prob(y,1)<=1,"pair law")
            if prime[y]:
                require(p==0,"actual opposite")
            if not prime[y] and gcd(y,W)>1:
                require(p==p1==prime[x],"marked composite")
            if not prime[x] and gcd(x,W)>1:
                require(not p and not p1,"rough addition")
            if p!=p1:
                changed+=1
            rows+=1
    require(0<changed<rows,"nontrivial law")
    print("marked rows and sampling support PASS",rows,changed)


if __name__=="__main__":
    elementary_cutoffs()
    sample()
