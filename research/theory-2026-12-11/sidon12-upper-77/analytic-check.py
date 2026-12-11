#!/usr/bin/env python3
"""Exact supporting arithmetic for the size-78 exclusion; no solver verdict."""
from collections import Counter
from fractions import Fraction
from itertools import combinations

N = 78
M = 1 << 12
T2 = M*N - N*N
T4 = M*(3*N*N-2*N) - N**4
assert (T2,T4,T4-100*T2) == (313404,37106160,5765760)

# Actual seven-line Fano width patterns, including the forbidden full corner.
P = range(1,8)
L = [[x for x in P if (u & x).bit_count()%2==0] for u in P]
def comps(n,k):
    if k==1:
        yield (n,)
    else:
        for i in range(n+1):
            for a in comps(n-i,k-1):
                yield (i,*a)
c = Counter()
for d in comps(6,7):
    if any(sum(d[x-1] for x in l)<2 for l in L):
        continue
    norm = tuple(sorted([9-v for v in d], reverse=True))
    c[norm] += 1
    if norm != (9,8,8,8,8,8,8):
        assert any(sorted([d[x-1] for x in l])==[0,0,2] for l in L)
assert c == Counter({(9,9,9,9,7,7,7):7,(9,9,8,8,8,8,7):21,(9,8,8,8,8,8,8):7})

# Rank exclusions versus the Fourier parseval inequality.
for s, left in [(1,Fraction(3)),(2,Fraction(9,2))]:
    assert (76-64)*(1-Fraction(1,2**s))/2 == left > 2**s
assert (76-64)*Fraction(1,2)>1
assert 76>64
pal = [-10,-2,6,14]
for eta in (0,1):
    T = 330-25*eta
    assert 18096-(920*eta+24*T)==160*(78-2*eta)-2304
    for h in (0,1,2):
        a = [1500-30*eta-80*h-2*T,-1944+122*eta-80*h+6*T,2980-154*eta+144*h-6*T,-489+62*eta+16*h+2*T]
        moments = [sum(k*v**j for k,v in zip(a,pal)) for j in (0,1,2,4)]
        assert moments == [2047,2048*h-78,2048*(78+2*eta)-78**2,2048*(18096+920*eta+24*T)-78**4]
        assert a[1]+a[3]+1==208-16*eta-64*h
        assert 0 < a[1]+a[3]+1 < 256

# Actual even frequencies, doubled quotient directions and outsider inequality.
assert ((32*12-78+10*31)//24)==25
assert ((3003-2047+2)//3,(2850-1971+2)//3)==(319,293)
ceil = lambda a,b: -(-a//b)
for eta,T,left,m in [(0,319,563200,31),(1,293,743424,41)]:
    a = 2048*(78+2*eta)-78**2
    b = 2048*(18096+920*eta+24*T)-78**4
    assert b-104*a+400*2047 == left
    assert ceil(left,18432) == m > 25

print("Size-78 finite arithmetic checks: Fano profiles 7/21/7; restricted rank and outsiders certified.")
