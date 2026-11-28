#!/usr/bin/env python3
"""Independent stable-frame and joint finite-place congruence checks."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations,product
from math import gcd


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def exterior(a,b):
    return [a[i]*b[j]-a[j]*b[i] for i,j in combinations(range(len(a)),2)]


def stable():
    planes=states=covols=0
    for x,y in product(range(-17,18),range(-16,17)):
        r0=(1,0,Q(x,2),Q(y,3))
        r1=(0,1,Q(y,3),Q(x,2))
        w=tuple(36*z for z in exterior(r0,r1))
        assert all(z.denominator==1 for z in w)
        P=tuple(int(z) for z in w)
        assert P==(36,12*y,18*x,-18*x,-12*y,9*x*x-4*y*y)
        g=gcd(*P)
        assert 36%g==0
        assert g==gcd(36,12*(y+36),18*(x-36),9*(x-36)**2-4*(y+36)**2)
        c0=(-Q(x,2),-Q(y,3),1,0)
        c1=(-Q(y,3),-Q(x,2),0,1)
        assert all(dot(a,b)==0 for a,b in product((r0,r1),(c0,c1)))

        coherent=[]
        for a,b in product(range(6),repeat=2):
            possible=(3*x*a+2*y*b)%6==(2*y*a+3*x*b)%6==0
            v=tuple(a*c+b*d for c,d in zip(c0,c1))
            assert possible==all(Q(k).denominator==1 for k in v)
            coherent.append(possible)
            # Compare direct, q^2-coordinate, and translated parameter
            # versions on a rational coefficient with denominator q.
            a6,b6=(3*a+2*b)%19-9,(5*a+7*b)%23-11
            n=tuple(a6*c+b6*d for c,d in zip(c0,c1))
            gamma=all((6*Q(k)).denominator==1 and (6*Q(k))%36==0 for k in n)
            direct=all((Q(k)/6).denominator==1 for k in n)
            assert gamma==direct
            c0p=(-Q(x+36,2),-Q(y-36,3),1,0)
            c1p=(-Q(y-36,3),-Q(x+36,2),0,1)
            assert direct==all((Q(a6*c+b6*d)/6).denominator==1 for c,d in zip(c0p,c1p))
            states+=1
        index=36//sum(coherent)
        assert index==36//g and sum(coherent)==g
        disc=dot(c0,c0)*dot(c1,c1)-dot(c0,c1)**2
        assert index*index*disc==Q(sum(z*z for z in P),g*g)
        covols+=1
        planes+=1
    return planes,states,covols


def exponent(x,p,s):
    a=0
    for _ in range(s):
        if x%p:
            break
        x//=p
        a+=1
    return a


def label(x,y,p,s):
    return min(exponent(x*(x-1),p,s),exponent(y,p,s))


def crt():
    d2=Counter(label(x,y,2,3) for x in range(1,8,2) for y in range(0,8,2))
    d3=Counter(label(x,y,3,2) for x,y in product(range(9),repeat=2))
    product_count=Counter({(i,j):a*b for i,a in d2.items() for j,b in d3.items()})
    seen=Counter((label(x,y,2,3),label(x,y,3,2))
                 for x in range(1,72,2) for y in range(0,72,2))
    assert product_count==seen
    for i,j in ((0,0),(1,-2),(2,5)):
        offset=Counter((label(72*i+x,72*j+y,2,3),label(72*i+x,72*j+y,3,2))
                   for x in range(1,72,2) for y in range(0,72,2))
        assert offset==seen
    return sum(seen.values()),len(seen),3


if __name__=="__main__":
    print("stable planes, q-square coordinate tests, covolume identities:",*stable())
    print("conditional CRT residues, valuation labels, translated boxes:",*crt())
