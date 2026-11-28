#!/usr/bin/env python3
"""Exact root cutoffs and finite degree-arity positivity examples."""
from collections import Counter
from fractions import Fraction as Q
from random import Random

if not __debug__:
    raise RuntimeError("Run in normal Python mode.")

def bracket(d,B):
    low,high=B,2*B
    while high-low>1:
        a=(low+high)//2
        if (a-B)*(a+B)**(d-1)<=B**d:
            low=a
        else: high=a
    assert (low-B)*(low+B)**(d-1)<=B**d<(high-B)*(high+B)**(d-1)
    return low,high

def rankcuts():
    D=10**9
    ks=[4,7,13,25,47,92,181,359,714,1424,2844]
    for d,k in enumerate(ks,3):
        l,h=bracket(d,D)
        assert h**(k-1)<2*D**(k-1) and l**k>2*D**k
        assert (l-D)*(l+D)**(d-1)<D**d
    return ks

def direct(n,E):
    bits=[sum(1<<a for a in p) for p in E]
    return sum((-1)**sum((x&w)==w for w in bits) for x in range(1<<n))

def cases():
    rng=Random(2026112801)
    c=0
    for d,k in [(3,4),(3,5),(4,7),(5,13)]:
        n=2*k
        if k>=13: n=k+2 # enough distinct monomials without a full regular pattern
        for j in range(5):
            E=set()
            for r in range(d):
                p=list(range(n));rng.shuffle(p)
                for i in range(0,n-k+1,k):
                    E.add(tuple(sorted(p[i:i+k])))
            E=sorted(E)
            if j%2 and k==4:
                E.append((0,1,n,n+1))
                if max(Counter(a for e in E for a in e).values())>d:
                    E=E[1:-1]+[(0,1,n,n+1)]
                n0=n+2
            else: n0=n
            D=Counter(a for e in E for a in e)
            if max(D.values())>d:
                continue
            q=Q(bracket(d,10**9)[0],10**9)
            for e in E:
                b=sum(D[a]==2 for a in e);h=sum(D[a]>=3 for a in e)
                if not h: continue
                assert Q(2)**(2*h+b+2-2*len(e))<q**(2*h)
            assert direct(n0,E)>0
            c+=1
    assert c>=16
    return c

if __name__=="__main__":
    print("PASS",{"integer_cutoffs":rankcuts(),"signed_gap_cases":cases()})
