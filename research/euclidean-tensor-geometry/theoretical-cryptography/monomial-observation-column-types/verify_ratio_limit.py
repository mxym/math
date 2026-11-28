#!/usr/bin/env python3
"""Independent exact signed-ratio panels and limiting mass identities."""
from collections import Counter
from fractions import Fraction
from math import gcd

def box(m,n):
    counts=Counter(Fraction(a,b) for a in range(1,m+1) for b in range(1,n+1))
    hist=Counter()
    for a in range(1,m+1):
        for b in range(1,n+1):
            d=gcd(a,b)
            r=min((m*d)//a,(n*d)//b)
            assert r==counts[Fraction(a,b)]
            hist[r]+=1
    rows=[]
    for j in (1,2,3,5):
        tail=sum(v for r,v in hist.items() if r>=j)
        # Partition all sampled pairs by their actual gcd. In gcd layer d,
        # both reduced primitive coordinates must lie below H/max(d,j).
        predicted=sum(
            sum(gcd(a,b)==1
                for a in range(1,m//max(d,j)+1)
                for b in range(1,n//max(d,j)+1))
            for d in range(1,min(m,n)+1))
        assert tail==predicted
        rows.append(tail)
    return len(counts),rows

def limit_identities():
    s=Fraction(0)
    squares=Fraction(1)
    for j in range(1,301):
        coeff=Fraction(2*j+1,j*(j+1)**2)
        assert coeff==Fraction(1,j)-Fraction(j,(j+1)**2)
        assert coeff>0
        s+=coeff
        squares+=Fraction(1,(j+1)**2)
        assert s==squares-Fraction(1,j+1)
    assert Fraction(3,4)==Fraction(2*1+1,1*(1+1)**2)
    return 300,Fraction(3,4)

if __name__=="__main__":
    print("finite signed-ratio boxes and separately counted tails:",
          [(m,n,box(m,n)) for m,n in ((7,9),(12,21),(17,34),(51,31))])
    print("exact limiting telescoping panels and zeta-scaled singleton:",*limit_identities())
