#!/usr/bin/env python3
"""Exact finite checks for the profiled postselection normalizer and robust gap."""
from fractions import Fraction as F
from itertools import product
from math import comb, isqrt
if not __debug__:
    raise RuntimeError("Run without -O")

def add(a,b,s=1,t=1):
    return [(s*a[i] if i<len(a) else 0)+(t*b[i] if i<len(b) else 0)
            for i in range(max(len(a),len(b)))]
def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for j,v in enumerate(b):
            c[i+j]+=u*v
    return c
def ev(a,x):
    y=0
    for z in a[::-1]:
        y=y*x+z
    return y

def build(Q,ell):
    m=(isqrt(Q-1)+1)*(ell+2)
    p=[Q+1,-2*Q]
    a,b=[1],p
    for _ in range(2,m+1):
        a,b=b,add(mul(p,b),a,2,-(Q-1)**2)
    den=b[0]**2
    sq=mul(b,b)
    assert den==sq[0]
    return m,den,b,[-v for v in sq[1:]]

def numerator(co,a,b,h):
    largest=len(co)
    return sum(v*a*b**j*h**(largest-j-1) for j,v in enumerate(co))

g=0
checked_int=0
for Q in (2,3,4,5,9,17,34,64,101):
    for ell in (1,2,4,6):
        m,den,c,co=build(Q,ell)
        assert len(co)==2*m
        M=16*Q
        I=sorted(set(range(17)) | {M-j for j in range(13)} |
                 {j*M//80 for j in range(81)} | {16*j for j in range(min(Q,16)+1)})
        for i in I:
            z=F(i,M)
            u=ev(c,z)
            assert -c[0]<=u<=c[0]
            p=ev(co,z)/den
            for r in (0,z/4,z/2,z):
                v=p*r
                assert 0<=v<=1
                if i>=16:
                    assert F(0)<=r/z-v<=F(1,2**ell)
                elif not z:
                    assert not v
                g+=1
        for H in (73,1<<49,(1<<83)+7):
            for b in (0,1,H//Q+1,H-2,H):
                for a in (0,b//2,b):
                    ans=numerator(co,a,b,H)
                    out=F(ans,den*H**(2*m))
                    assert out==ev(co,F(b,H))*F(a,H)/den
                    assert 0<=out<=1
                    checked_int+=1

def majority_numerator(a,h,k):
    return sum(comb(k,j)*a**j*(h-a)**(k-j) for j in range(k//2+1,k+1))
def amp(p,k):
    return F(majority_numerator(p.numerator,p.denominator,k),p.denominator**k)

# Three very different GapP profile scales become a single denominator.
scales=(73,(1<<83)+7,(1<<110)-29)
Q=11
m,den,c,co=build(Q,4)
planes=[h**(2*m) for h in scales]
H=den
for v in planes:
    H*=v
for choice,base in enumerate(scales):
    mult=1
    for i,factor in enumerate(planes):
        if i!=choice:
            mult*=factor
    for outer in (0,base//Q+1,base):
        for inner in (0,outer//3,(2*outer+2)//3,outer):
            w=numerator(co,inner,outer,base)*mult
            assert F(w,H)==F(numerator(co,inner,outer,base),den*planes[choice])
            if outer and 3*inner<=outer:
                assert amp(F(w,H),51)<=F(1,3)
            if outer>=F(base,Q) and 3*inner>=2*outer:
                assert amp(F(w,H),51)>=F(2,3)

def simulate(w,coins,oracle):
    off=oracle("00")
    if coins^off:
        a,b=oracle("1"),oracle("010")
    else:
        b,a=oracle("010"),oracle("1")
    agree=(oracle("00")==off)
    extra=oracle("001" if oracle("00") else "11")
    assert agree
    bit=int(a and not b)
    if coins==1 and extra==1 and oracle("1")!=a:
        raise AssertionError("two readings of the same answer must agree")
    return 1 if bit==w else -1

prob={"00":F(3,7),"1":amp(F(2,3),65),"010":amp(F(1,3),65),
      "001":F(5,14),"11":F(3,9)}
names=list(prob)
D=1
for a in prob.values():
    D*=a.denominator
A={q: int(p*D) for q,p in prob.items()}
for w in (0,1):
    direct=F(0)
    for values in product((0,1),repeat=len(names)):
        table=dict(zip(names,values))
        weight=F(1)
        for z,bit in table.items():
            weight*=prob[z] if bit else 1-prob[z]
        val=sum(simulate(w,coins,table.__getitem__) for coins in (0,1))
        direct+=val*weight

    # Simulate only observed queries, cache repeats, pad unused slots.
    branch_gap=0
    for coins in (0,1):
        for guesses in product((0,1),repeat=len(names)):
            seen={}
            counts=[0]
            wgt=[1]
            def query(z):
                if z not in seen:
                    bit=guesses[counts[0]]
                    counts[0]+=1
                    seen[z]=bit
                    wgt[0]*=A[z] if bit else D-A[z]
                return seen[z]
            val=simulate(w,coins,query)
            if any(guesses[counts[0]:]):
                continue
            branch_gap+=val*wgt[0]*D**(len(names)-counts[0])
    assert F(branch_gap,D**len(names))==direct
    assert (direct>0)==(w==1)

print("PASS",g,"bounded rational samples;",checked_int,
      "homogeneous integer lifts; three profile scales; exact robust adaptive/repeated-query gap")
