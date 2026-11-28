"""Exact integral interface checks for three polynomial bridge shapes."""
from fractions import Fraction as Q
from itertools import product
from random import Random

def mv(P,z):return tuple(sum(a*b for a,b in zip(row,z)) for row in P)
def fit(P,a,b):
    if not P[1][1]:
        raise AssertionError("this fixture picks the second column nonzero")
    y=Q(b-P[1][0]*a,P[1][1])
    return (a,int(y)) if y.denominator==1 else None

tests=growing=constant=0
for r in range(1,7):
    for t in range(13,35):
        for a,b in product(range(-4,5),repeat=2):
            u=t**r
            for k,P in enumerate((((1,0),(u,1)),((1,u),(0,1)),((1,t),(1,t+1)))):
                z=fit(P,a,b)
                if k==0:
                    assert z==(a,b-u*a) and mv(P,z)==(a,b)
                    growing+=a!=0
                elif k==1:
                    assert z==(a,b) and mv(P,z)==(a+u*b,b)
                    growing+=b!=0
                else:
                    assert z==((a,0) if a==b else None)
                    if z is not None:assert mv(P,z)==(a,a);constant+=1
                tests+=1
# Independent exact grid check for a polynomial part with bounded coefficient
# denominators and a strictly smaller, nonzero proper rational correction.
rng=Random(174885)
frac=0
for _ in range(130):
    q=rng.randrange(2,21)
    m=rng.choice([a for a in range(-20,21) if a])
    p=[rng.randrange(-9,10) for _ in range(4)]
    r=rng.randrange(1,7)
    for t in [2+q*abs(m),10**7,2**100+11]:
        f=Q(sum(c*t**i for i,c in enumerate(p)),q)
        e=Q(m,(t+1)**r)
        assert 0<abs(e)<Q(1,q) and (f+e).denominator!=1
        frac+=1
print("exact polynomial-bridge interface panels:",tests,"; developing families:",growing,"; constant cases:",constant)
print("proper rational remainder and integer-grid checks:",frac)
