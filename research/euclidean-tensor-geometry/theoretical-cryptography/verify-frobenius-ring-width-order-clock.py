#!/usr/bin/env python3
"""Finite exact non-chain Frobenius width/order checks in two presentations."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod
import random

E=tuple(range(16))

def mul_equal(a,b):
    out=0
    for i in range(4):
        for j in range(4):
            if a>>i&1 and b>>j&1 and not (i&j):
                out^=1<<(i|j)
    return out

def decode_mixed(a): return a%4,a//4

def add_mixed(a,b):
    x,y=decode_mixed(a)
    u,v=decode_mixed(b)
    return (x+u)%4+4*((y+v)%4)

def mul_mixed(a,b):
    x,y=decode_mixed(a)
    u,v=decode_mixed(b)
    return (x*u)%4+4*((x*v+y*u)%4)

def test_ring(name, add, mul, maximal, x, y):
    def sumr(xs):
        out=0
        for a in xs: out=add(out,a)
        return out
    def ann(U): return frozenset(a for a in E if all(mul(a,b)==0 for b in U))
    def sm(A,B): return frozenset(add(a,b) for a in A for b in B)
    ideals={frozenset([0])}
    for a in E:
        Ja=frozenset(mul(a,b) for b in E)
        ideals|={sm(J,Ja) for J in ideals}
    L=ann(maximal)
    m2=frozenset([0])
    for a,b in product(maximal,repeat=2):
        c=mul(a,b)
        m2=sm(m2,frozenset(mul(c,j) for j in E))
    K=ann(m2)
    assert L==m2 and (len(maximal),len(m2),len(K))==(8,2,8)
    assert sorted(len(J) for J in ideals if J<=K)==[1,2,4,4,4,8]
    assert ann([x,y])==L
    assert all(mul(r,a) in L for r,a in product(maximal,K))

    # Check the exact Möbius-like kernel possibilities from concrete ambient vectors.
    ker_counters={}
    for m in (1,2,3):
        d=F(1,2**m)
        C=Counter()
        for fe in product(E,repeat=m):
            U=frozenset(a for a in K if all(mul(a,b)==0 for b in fe))
            C[U]+=1
        ker_counters[m]=C
        expected={1:1-d,2:d-3*d*d+2*d**3,4:d*d-d**3,8:d**3}
        for J in ideals:
            if J<=K:
                assert F(C[J],16**m)==expected[len(J)]
                assert F(sum(h for U,h in C.items() if J<=U),16**m)==d**(len(J).bit_length()-1)
    def prob(m,k):
        e=F(1,2**k)
        return sum(F(h,16**m)*e**(3-(len(U).bit_length()-1)) for U,h in ker_counters[m].items())
    for m,k in product((1,2,3),repeat=2):
        d,e=F(1,2**m),F(1,2**k)
        assert prob(m,k)-prob(k,m)==2*d*e*(d-e)*(1-d)*(1-e)
    assert prob(1,2)-prob(2,1)==F(3,128)

    # Direct ambient two-matrix enumeration, in both actual shape orders.
    for m,k in ((1,2),(2,1)):
        good=0
        for fe in product(E,repeat=m):
            killed={a for a in E if all(mul(a,u)==0 for u in K)}
            row_good=0
            for row in product(E,repeat=m):
                z=sumr(mul(a,b) for a,b in zip(row,fe))
                row_good+=z in killed
            good+=row_good**k
        assert F(good,16**(m+m*k))==prob(m,k)
    # R^2 -> R (pick first coordinate) -> R^2 (multiply by (x,y))
    # increases socle rank back to two, so a second width-one rank bottleneck is possible.
    assert len(ann([x,y]))==2 and len(K)//len(L)==4
    print(name,'ideal count, direct width-swap defect:',len(ideals),prob(1,2)-prob(2,1))

test_ring('F2[x,y]/(x^2,y^2)', int.__xor__,mul_equal, tuple(a for a in E if a%2==0), 2,4)
test_ring('Z4[x]/(x^2)',add_mixed,mul_mixed,tuple(a for a in E if a%2==0),2,4)

# Independent, purely numerical length-capacity accounting with arbitrarily
# increasing and decreasing widths. These are not sampled ring parameters.
rng=random.Random(87)
checked=0
for e,q in product(range(1,8),range(2,9)):
    for _ in range(80):
        W=[rng.randrange(1,15) for i in range(25)]
        length=rng.randrange(1,400)
        B=rng.randrange(0,5)
        low=[]
        for m in W:
            if length<=B: break
            if e*m<length: low.append(m)
            length=rng.randrange(min(length,e*m)+1)
        assert all(x>y for x,y in zip(low,low[1:]))
        clock=sum(F(1,q**m) for m in low)
        assert clock<=F(1,q**min(W))/(1-F(1,q))
        checked+=1
print('large-start length-capacity clock lists:',checked)
