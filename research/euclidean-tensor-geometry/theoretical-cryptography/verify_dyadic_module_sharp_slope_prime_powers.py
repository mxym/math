#!/usr/bin/env python3
"""Finite checks of prime-power theta weight expansions and endpoint estimates."""
from fractions import Fraction as F
from itertools import product

import mpmath as mp


def expansion():
    local=joint=0
    for P,a,k in product((3,5,9,13,25),(1,2,4,8),(1,2,4)):
        ws=[1]+[P**(k*b)-P**(k*(b-1)) for b in range(1,a+1)]
        for b0 in range(a+1):
            assert F(sum(ws[:b0+1]),P**(k*a))==F(1,P**(k*(a-b0)))
            local+=1
        for gs in (1,2,3):
            total=sum(F(mpint(ws,i),P**(k*a*gs))
                      for i in product(range(a+1),repeat=gs))
            assert total==1
            for ell in (k+1,k+2,k+5):
                upper=sum(F(1,P**((ell-k)*sum(i)))
                          for i in product(range(a+1),repeat=gs))
                assert upper<=(1-F(1,P**(ell-k)))**(-gs)
                joint+=1
    return local,joint


def mpint(A,I):
    ans=1
    for i in I: ans*=A[i]
    return ans


def residue_counts():
    # q=25, two split factors with roots ±7; q=9, one unramified factor.
    count=0
    for p,a,n,roots in [(5,2,2,(7,18)),(3,2,2,())]:
        q=p**a
        d=2 if not roots else 1
        P=p**d
        def mul(x,y):
            return ((x[0]*y[0]-x[1]*y[1])%q,(x[0]*y[1]+x[1]*y[0])%q)
        def val(a):
            b=0
            while b<2 and a%p==0: b+=1;a//=p
            return b
        R=list(product(range(q),repeat=n))
        for v in R:
            if roots:
                bs=tuple(val((v[0]+r*v[1])%q) for r in roots)
            else:
                bs=(min(map(val,v)),)
            N=sum(all(w==0 for w in mul(a,v)) for a in R)
            exact=F(N,len(R))
            assert exact==F(1,P**sum(2-b for b in bs))
            count+=1
    return count


def theta(s):
    if s>=1: return s*theta(1/s) if s>1 else 1+2*sum(mp.exp(-mp.pi*j*j) for j in range(1,12))
    return 1+2*sum(mp.exp(-mp.pi*(j/s)**2) for j in range(1,12))


def interiors():
    count=0
    for p in (2,3,5,13,31):
        for a,h,l in product((32,52,80),(8,16,25),(2,3,5,7)):
            for k in range(1,l):
                r=mp.mpf(k)/l
                q=p**a
                s=mp.power(q,r)
                C=lambda b:mp.power(p,-k*b)*theta(s/(p**(a-b)))**l
                cap=(1+max(mp.power(2,-r),mp.power(2,-(1-r))))/2
                vals=[C(b) for b in range(a+1)]
                brute=sum(v**h for v in vals[1:-1])
                assert brute<=2*cap**(l*h),(p,a,h,l,k)
                odd=sum(v**h for v in vals)
                mx=max(vals[0],vals[-1])
                assert odd<=4*mx**h
                # Staircase contribution is at most endpoint comparison.
                ev=sum(vals[j]**(h-i)*vals[j+1]**i
                       for j in range(a) for i in range(h))+vals[-1]**h
                assert ev<=2*h*odd
                count+=1
    return count


if __name__=="__main__":
    mp.mp.dps=38
    print("PASS local weights / joint bounds =",*expansion(),
          "; actual residues =",residue_counts(),"; theta cases =",interiors())
