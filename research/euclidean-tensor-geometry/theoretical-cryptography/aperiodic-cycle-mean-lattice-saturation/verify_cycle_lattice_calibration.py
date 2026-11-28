"""Exact count and lattice comparisons for two constrained Jordan graphs."""
from fractions import Fraction as Q
from math import gcd
from itertools import combinations


def outputs(paired, nmax):
    # If the path is in u, its next edge returns it to q.
    q={(0,0)}
    u=set()
    yield 0,q,u
    for n in range(nmax):
        qu={(a+1,b+n) for a,b in q}
        vq={(a+paired,b+paired*n) for a,b in u}
        q,u=q|vq,qu
        yield n+1,q,u


def all_expected(n, paired):
    out=set()
    for k in range(n//2+1):
        lo=k*(k-1)
        hi=k*(n-k-1)
        for a in range(lo,hi+1):
            out.add((2*k,2*a+k) if paired else (k,a))
    return out


def det(a,b):
    return a[0]*b[1]-a[1]*b[0]


check_count=0
for paired in (0,1):
    hist={}
    for n,q,u in outputs(paired,60):
        assert q==all_expected(n,paired)
        if n:
            assert u=={(a+1,b+n-1) for a,b in hist[n-1]}
        else:
            assert not u
        hist[n]=q
        assert len(q)==sum(k*(n-2*k)+1 for k in range(n//2+1))
        check_count+=1
    G=tuple(hist[3])
    index=gcd(*(abs(det(a,b)) for a,b in combinations(G,2)))
    assert index==(4 if paired else 1)
    reached=hist[60]
    for k,s in reached:
        assert not paired or (k%2==0 and s%2==(k//2)%2)
    for a,b in G:
        if paired:
            assert a%2==0 and (b+3*a)%2==(a//2)%2
    maximum=Q(1) if paired else Q(1,2)
    area=maximum**2*(Q(1,2)-Q(1,3))
    assert area/index==Q(1,24)
    print(f"paired={paired}: cycle-body area={area}; lattice index={index}; constant={area/index}")

print(f"exact closed and endpoint panels: {check_count} lengths across two graphs")
