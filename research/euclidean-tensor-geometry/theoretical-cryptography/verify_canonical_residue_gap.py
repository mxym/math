#!/usr/bin/env python3
"""Exact checks for FactorCanonicalResidueGap.md."""
from fractions import Fraction as F
from itertools import product
from math import lcm


def setup(m):
    ell=(2*m).bit_length()+3
    A=16*m
    B=1<<ell
    assert B//2<=A<B-1 and B>=32
    return A,B,ell


def census(z,r,F_eval):
    # Bit 0 selects; bits [1,r] are logical inputs, bit r+1 is free.
    if z&1:
        return z==1
    y=(z>>1)&((1<<r)-1)
    return (z>>(r+2))==0 and F_eval(y)


def theorem(m,H,h,count,nC):
    A,B,ell=setup(m)
    p = (F(A*nC,1<<h)+F(2*count+1,1<<H)+F(B-A-1,2))/B
    n = A*(1<<(H-h))*nC+2*count+1+(B-A-1)*(1<<(H-1))
    assert p == F(n,1<<(H+ell))
    assert p.numerator==n and p.denominator==1<<(H+ell)
    odd=(p.numerator-(B-A-1)*(1<<(H-1)))%(2*m)
    assert odd%2==1 and (odd-1)//2==count%m
    bias=1-2*p
    assert bias.denominator==1<<(H+ell-1)
    assert bias.numerator==(1<<(H+ell-1))-n
    return p


def check_census_and_arithmetic():
    for r, m, h in product(range(5),[1,2,3,4,5,13,16,33],range(6)):
        for c in range((1<<r)+1):
            H=max(2,h,r+3)
            obs=sum(census(z,r,lambda q:q<c) for z in range(1<<H))
            assert obs==2*c+1
            for nC in [0, 1<<h, 1, (1<<h)-1]:
                p=theorem(m,H,h,c,nC)
                if F(nC,1<<h)<=F(1,100):
                    assert p<F(1,3)
                if F(nC,1<<h)>=F(99,100):
                    assert p>F(2,3)
    mods=[2,4,5,11,17]
    m=lcm(*mods)
    lo=theorem(m,25,4,31,0)
    hi=theorem(m,25,4,31,16)
    assert lo.denominator==hi.denominator and lo<F(1,3)<F(2,3)<hi
    assert all(lo.numerator%d==hi.numerator%d for d in mods)
    print("exact census, reduced dyadic denominator and same-residue opposite decision gaps")


def H_gate(v,k):
    out=[0]*len(v)
    for x,value in enumerate(v):
        z=x&~(1<<k)
        out[z]+=value
        out[z|(1<<k)]+=value*(-1)**((x>>k)&1)
    return out


def physical_reader(m,H,r,source_word,F_eval):
    A,B,ell=setup(m)
    # q0/q1 source register, H census bits, ell selector bits, fair and target.
    size=2+H+ell+2
    st=[1]+[0]*((1<<size)-1)
    hs=0
    for gate,a,b in source_word:
        if gate=="h":
            st=H_gate(st,a)
            hs+=1
        else:
            trans=[0]*len(st)
            for x,w in enumerate(st):
                active=1 if gate=="x" else ((x>>a)&1)
                trans[x^(active<<b)]=w
            st=trans
    nC=sum(y*y for x,y in enumerate(st) if x&1)
    for i in range(2,size-1):
        st=H_gate(st,i)
    sig=[0]*len(st)
    target=1<<(size-1)
    for x,w in enumerate(st):
        z=(x>>(2+H))&(B-1)
        g=census((x>>2)&((1<<H)-1),r,F_eval)
        out=(x&1) if z<A else (g if z==A else ((x>>(size-2))&1))
        # Semantics of the reversible Boolean reader (e.g. Toffoli with scratch).
        sig[x^(target*int(out))]=w
    hfull=hs+(size-3)
    assert sum(y*y for y in sig)==1<<hfull
    p=F(sum(y*y for x,y in enumerate(sig) if x&target),1<<hfull)
    return p,nC,hs


def check_physical():
    words = [[],[("x",0,0)],[("h",0,0)],[("h",1,0),("cx",1,0)],
             [("h",0,0),("h",1,0),("cx",0,1),("h",0,0)]]
    for m,H in [(1,4),(2,5),(5,5)]:
        for word in words:
            F_eval=lambda y:y!=0
            p,nC,h=physical_reader(m,H,2,word,F_eval)
            assert p==theorem(m,H,h,3,nC)
    print("exact physical circuit weights with unconditional Hadamards and reversible final bit")


if __name__=="__main__":
    check_census_and_arithmetic()
    check_physical()
