#!/usr/bin/env python3
"""Finite exact checks for EvenPairTail.md. These do not test asymptotics."""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from math import gcd

from finite import require


def hinge(a,w):
    return sum((-1)**k*max(0,w-sum(t)) for k in range(len(a)+1)
               for t in combinations(a,k))


def local():
    count=0
    for p in (2,3,5,7,11,13,17,19):
        for N in range(0,2*p,2):
            for q in range(1,p):
                for b in {1,p-1}:
                    hit=0
                    for x,y in product(range(p),repeat=2):
                        f=(N-b*x*y)*pow(q,-1,p)%p
                        hit+=int(x*y*f%p==0)
                    require(hit==(2*p-1 if N%p==0 else 3*p-2),("roots",p,N,q,b))
                    count+=1
    print("four-variable sieve residue counts PASS",count)


def scores():
    checks=0
    for r in range(1,9):
        for u in combinations_with_replacement(range(1,7),r):
            L=sum(u)
            value=hinge(u,Q(L,2))*2/L
            if r%2:
                require(value==int(r==1),("odd",u,value))
            if r==2:
                require(value==Q(2*u[0],L),("two",u,value))
            if r==4:
                formula=-4*min(Q(u[0],L),max(0,Q(1,2)-Q(u[-1],L)))
                require(value==formula,("four",u,value,formula))
            for j in {min(r,2),max(0,r-2)}:
                if j<2:
                    continue
                a,b=u[:j],u[j:]
                require(hinge(a,-1)==hinge(a,sum(a)+1)==0,("support",a))
                cut=Q(L,2)
                split=sum((-1)**k*hinge(a,cut-sum(t)) for k in range(len(b)+1)
                          for t in combinations(b,k))
                require(2*split/L==value,("split",u,j,value,split))
            checks+=1
    print("signed subset sums and both low even ranks PASS",checks)


def margins():
    # Check without decimal rounding using sqrt(2)<1.415 and log(4)<1.39.
    require(Q(102,100)*Q(1415,1000)+Q(4,100)<Q(3,2),"rank moment")
    require(Q(1,10)+Q(1,5)*Q(139,100)-Q(1,2)<Q(-12,100),"sup error")
    require(Q(511,2000)+2*Q(2,100)<Q(31,100),"hyperbola remainder")
    require(Q(31,100)+Q(600,10**8)<Q(98-2,100)-Q(511,1000),"sieve remainder")
    require(Q(4,10**8)-Q(1,100)<Q(-5,1000),"box mesh")
    print("power margins PASS")


if __name__=="__main__":
    local()
    scores()
    margins()
