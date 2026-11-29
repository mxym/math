#!/usr/bin/env python3
"""Exact finite delay models for surviving colors and a real-relaxation foil."""
from fractions import Fraction as Q
from math import factorial

def evaluation(n,b,delay,capture,seeds):
    # Normalize the fundamental delay sequence at each step by the
    # highest possible power of the fixed denominator, using integer arithmetic.
    A=sum(capture); num,den=A.numerator,A.denominator
    Z=[1]*delay
    for t in range(delay,n):
        Z.append(Z[t-1]*(den if t%delay==0 else 1)+num*Z[t-delay])
    U=lambda t:Q(Z[t],den**(t//delay)) if t>=0 else Q(0)
    u,v=U(n-1),U(n-delay)
    ret=[n*b**n*(seed*u-cap*v) for seed,cap in zip(seeds,capture)]
    assert all(z>=0 for z in ret)
    return ret

def ex_bounds(x):
    # e^{-x} reciprocal of two rational bounds for e^x.
    s=sum((x**j/Q(factorial(j)) for j in range(18)),Q(0))
    term=x**18/Q(factorial(18))
    assert 0<=x<=3
    return 1/(s+term/(1-x/19)),1/s

physical=terminal=0
# The total intensity of first-left noncommon letters need not vanish.
# All scheduled captures are pure and every other level sends all words right.
for S,C,D in [(Q(1),Q(1,2),Q(1,4)),(Q(3,4),Q(4,3),Q(7,20)),(Q(6,5),Q(2,3),Q(1,2))]:
    lo,hi=ex_bounds(S)
    for n in (500,1000,2000):
        for j in (2,7,13):
            s=(S+C)/n
            b=1-s; p0=1-(S+C+D)/n
            seedS=(S/n)/b; seedC=(C/n)/b
            massC=(C/n)*p0**(j-1)/b**j
            wS,wC=evaluation(n,b,j,[Q(0),massC],[seedS,seedC])
            assert S*lo-Q(16,n)<=wS<=S*hi+Q(16,n)
            assert 0<=wC<=Q(20,n)
            physical+=1;terminal+=1
print(f"Whole-color survivor limits / captured-terminal errors: {physical} / {terminal}")

artificial=0
L,U=ex_bounds(Q(1))
for c in (Q(5,4),Q(2),Q(5,2)):
    for n in (500,1000,2000):
        for delay in (2,5):
            b=1-c/n
            alpha=(c-1)/n
            # Fractional split of the one available pure word; allowed
            # by the scalar relaxation but not by a binary partition.
            (value,)=evaluation(n,b,delay,[alpha],[(c/n)/b])
            assert L-Q(9,n)<=value<=U+Q(9,n)
            artificial+=1
print(f"Fractional-relaxation contrasts: {artificial}")
