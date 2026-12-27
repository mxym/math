#!/usr/bin/env python3
"""Formal shell arithmetic; not a graph construction."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
from collections import Counter

def phi(n,s):
    if not n:
        assert s == 0
        return 0
    a,b=divmod(s,n)
    return (n-b)*a*(a+1)//2+b*(a+1)*(a+2)//2

def cap(j,t,e=0,r=0,C=0):
    for k in range(40):
        if (k-j+5)**2+4*j-7-7*(t+e)-2*r<C: return k-1
    return None

def run():
    tests=0; crossed=0
    # Check K², norms and center defects by a different calculation.
    for j in range(6,26):
        for t in range(8):
            for r in range(min(2*t,2*(j-t),j)+1):
                for e in range(16):
                    d2=2*j+2*r; size=2*j
                    # <a,a>, <y+y',a> where a=1+Kw/2.
                    Eopp=2*e+2*d2
                    Aw=2*(2*e+Eopp)
                    K2w=21*d2-7*Aw+2*size**2
                    aa=99-11*size+F(K2w,4)
                    yy=100-d2
                    yya=-22+F(7*(4*t-2*j)+4*size,2)
                    q=F(yy,4)+aa+yya; z=F(yy,4)+aa-yya
                    assert q==102-29*j+2*j*j+14*t-14*e-4*r
                    assert z==146-23*j+2*j*j-14*t-14*e-4*r
                    for k in (0,1,2,4,7):
                        new=z+23*k+4*comb(k,2)+2*k*(-14+2*(10-j))
                        remain=F(new-11*(10-j+k),2)-k
                        assert remain==(k-j+5)**2+4*j-7-7*(t+e)-2*r
                    tests+=1; crossed+=bool(r)
    assert crossed
    # Direct small exhaustive convexity check: permits negative as well as
    # positive entries and tests the floor operation for negative s.
    dp={0:0}
    for n in range(1,9):
        dp={s:min((c+a*(a+1)//2 for a in range(-4,5) if (c:=dp.get(s-a)) is not None),default=10**9)
            for s in range(-4*n,4*n+1)}
        assert all(v==phi(n,s) for s,v in dp.items())
    assert cap(8,4)==1
    assert [cap(10,t,e) for t,e in [(5,0),(5,1)]]==[3,2]
    assert [cap(11,t,e) for t,e in [(5,1),(5,2)]]==[3,2]
    # All charge and signs in the small-difference proof.
    assert [t for t in range(8) if 14*t-2>=14 and 90-14*t>=22]==[2,3,4]
    assert [34+2*23+2*(2-7*adj)+4*(-14+4) for adj in (0,1)]==[44,30]
    assert 34+23+2*(-14+4)==37
    assert 37+23+2*(-14+6)==44
    assert [40+2*23+2*(2-7*adj)-56 for adj in (0,1)]==[34,20]
    assert 40+3*23+4*3-84==37
    assert 26+23-28==21
    deck=[53,77,83,106,154,166,169,212]
    hist=Counter()
    for i,j in combinations(range(8),2):
        for a,b in combinations(range(8),2):
            W=1<<a|1<<b
            hist[(deck[i]&W).bit_count()+(deck[j]&W).bit_count()]+=1
    assert dict(hist)=={0:20,1:208,2:328,3:208,4:20}
    print(f'formal tuples={tests}; crossed tuples={crossed}; all center-defect and convex checks PASS')
    print('016 t4/common blind negative <=1; t3/common clean <=5; no026 t2 marked 121(s)')
    print('020/022 layers per clean-root caps: 3,2 / 3,2; 016 empty 2x2: 20/784')
if __name__=='__main__': run()
