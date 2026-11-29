#!/usr/bin/env python3
"""Finite independent arithmetic fixtures on fully specified toy laws."""
from fractions import Fraction as F
from math import comb, factorial, log2, pi, erf, sin, exp, sqrt
from bisect import bisect_right
from random import Random
rng=Random(76229)

def fd_sum(fn,A,N,d):
    row=[fn(A+x) for x in range(d+1)]
    out=F(0)
    for k in range(d+1):
        out+=row[0]*comb(N,k+1)
        row=[b-a for a,b in zip(row,row[1:])]
    return out

def powersums(N,d):
    p=[N]
    for k in range(1,d+1):
        p.append((N**(k+1)-sum(comb(k+1,j)*p[j] for j in range(k)))//(k+1))
    return p

sums=0
for d in range(1,16):
    for k in range(40):
        a=[F(rng.randrange(-10,11),rng.randrange(1,8)) for _ in range(d+1)]
        M=rng.choice([rng.randrange(100),2**rng.randrange(20,90)+3])
        A=rng.randrange(-10,12)-2**rng.randrange(1,90)
        p=powersums(M,d)
        direct=sum(a[j]*comb(j,i)*A**(j-i)*p[i] for j in range(d+1) for i in range(j+1))
        assert fd_sum(lambda x:sum(a[j]*x**j for j in range(d+1)),A,M,d)==direct
        sums+=1

# Integer endpoints are too numerous to enumerate.  Compare exact univariate
# polynomial summation against a standardized integrated polynomial with a
# provable O(1/s) endpoint/Riemann error, for one positive scalar chart.
p=F("3.1415926535897932384626433832795028841971693993751058209749445923")
coef=[(-p)**i/factorial(i) for i in range(55)]
def poly(u):
    v=u*u
    out=F(0)
    for a in reversed(coef):
        out=out*v+a
    return out
huge=0
for H in [39,67,100]:
    S=1<<H
    val=fd_sum(lambda k:poly((k-F(1,3))/S),-S,2*S,2*(len(coef)-1))/S
    integ=sum(2*a/(2*i+1) for i,a in enumerate(coef))
    assert abs(val-integ)<=F(100,S)
    huge+=1

# Rational interval oracle guard with nondyadic and dyadic boundaries.
guard=0
for _ in range(30):
    weights=[rng.randrange(1,15) for i in range(1+rng.randrange(2,16))]
    z=sum(weights)
    cum=[F(0)]
    for w in weights: cum.append(cum[-1]+F(w,z))
    prob=[F(w,z) for w in weights]
    count=0.
    for r in range(0,12):
        S=1<<r
        prec=1<<(r+8)
        clo=[F((t*prec)//1,prec) for t in cum]
        chi=[F(-((-t*prec)//1),prec) for t in cum]
        gave=0
        for j in range(S):
            lo,hi=F(j,S),F(j+1,S)
            mid=(lo+hi)/2
            k=bisect_right(cum,mid)-1
            ok=chi[k]<lo and hi<clo[k+1]
            if ok:
                assert cum[k]<lo and hi<cum[k+1]
                gave+=1
            elif min(mid-cum[k],cum[k+1]-mid)>=F(4,S):
                raise AssertionError("guard erroneously misses a certified interior")
            guard+=1
        unstopped=1-gave/S
        assert unstopped<= min(1.,8*len(weights)/S)
        count+=unstopped
    assert count<=-sum(float(v)*log2(float(v)) for v in prob)+6

wrap=0
for s in (.5,1,2,3):
    for c in (-.25,0,.75,1.2):
        for x in (.0,.07,.41,.85,1.):
            f=x+sum(exp(-pi*s*s*k*k)/(pi*k)*(sin(2*pi*k*(x-c))-sin(-2*pi*k*c))
                    for k in range(1,45))
            g=sum(.5*(erf(sqrt(pi)*(x+m-c)/s)-erf(sqrt(pi)*(m-c)/s))
                  for m in range(-32,33))
            assert abs(f-g)<1e-12
            wrap+=1

print("PASS finite differences, wide no-loop fixtures, guarded dyadic cells, wrapped CDF:",
      sums,huge,guard,wrap)
