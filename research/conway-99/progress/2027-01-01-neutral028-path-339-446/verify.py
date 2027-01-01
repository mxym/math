#!/usr/bin/env python3
"""Integer checks for the marked path involutions. No library dependency."""
from itertools import combinations, product
from collections import Counter

def defect(f): return sum(x*(x+1)//2 for x in f)
def shifted(s,q,x): return s+23+2*(7*x+2*q)
def two(s,q,x,adj): return s+46+4-14*adj+4*(7*x+2*q)
assert shifted(28,0,-3)==9 and two(28,0,-2,0)==22
assert shifted(36,2,-3)==25 and two(36,2,-2,0)==46
assert shifted(39,3,-2)==46 and shifted(28,0,-2)==23 and shifted(23,1,-2)==22

# 0=x,1=y,2=z,3=edge cap xy,4=edge cap yz,5=other xz common.
base={(0,1),(1,2),(0,3),(1,3),(1,4),(2,4),(0,5),(2,5)}
free=[(3,4),(3,5),(4,5)]
assert 3*23+2*(2*(-5)+2)==53
assert 53+28-2*(3*7)==39 and 53+39-2*(13+6+13)==28
counts=Counter()
for fs in product(range(2),repeat=3):
    edges=base|{e for e,f in zip(free,fs) if f}
    M=[[int(tuple(sorted((i,j))) in edges) for j in range(6)] for i in range(6)]
    if any(sum(a*b for a,b in zip(M[i],M[j]))>2-M[i][j] for i,j in combinations(range(6),2)): continue
    ds=[3*(j<3)-sum(M[j][:3]) for j in range(6)]
    assert ds==[2,1,2,-2,-2,-2]
    for caps in product((-1,0),repeat=3):
        Z=[1,1,1,*caps];W=[d-z for d,z in zip(ds,Z)]
        if defect(W)>3:continue
        if -2 in W:
            u=W.index(-2);H=[w+3*(u==i)-M[u][i] for i,w in enumerate(W)]
            if defect(H)>1:continue
            assert caps==(-1,-1,0) and H[5]==1 and H[:3]==[0,0,0]
            # local returns using H and its marked-by-sign pivot only
            wh=[h-3*(i==5)+M[i][5] for i,h in enumerate(H)]
            assert wh==W and [d-w for d,w in zip(ds,wh)]==Z
            assert {i for i in range(6) if M[5][i] and H[i]==0}=={0,2}
            assert all(H[i]==-1 and not M[i][5] for i in (3,4))
            counts['446']+=1
        else:
            assert caps==(-1,-1,-1) and W==[1,0,1,-1,-1,-1]
            assert [d-w for d,w in zip(ds,W)]==Z
            counts['339']+=1
# All extra vertices see 0 or 1 sites of the path.
for k in (0,1):
    for z in (-1,0,1):
        if z>0 and k:continue
        w=-k-z
        assert -1<=w<=1 and -k-w==z
        if w>0:assert not k and z==-1
assert set(counts)=={'339','446'}

# Raw bound for each isolated t in a genuine 123. Enumerate all legal
# 7-matching occupancies among its 8 zero and 6 negative neighbors,
# and all nonnegative total degrees on those six in the negative graph.
hist=Counter()
for e,a,b,c in product(range(2),range(8),range(8),range(8)):
    if a+b+c!=7 or 2*a+c!=8 or 2*b+c!=6:continue
    assert b==a-1 and a>=1
    for negdeg in range(5):
        if negdeg<2*b:continue
        C=4-negdeg
        if C<0:continue
        upper=(a+e+C)//2
        assert upper<=2+e and (upper<3 or (e==1 and a==1 and negdeg==0))
        hist[e,upper]+=1
# Global 123 edge usage, all degree sequences of its at-most-two negative
# edges; for e=1 either 2K2 or P3, regardless of whether the latter occurs.
from math import comb
gmax={}
for e,dgs in ((0,[1,1]),(1,[1,1,1,1]),(1,[2,1,1])):
    degrees=dgs+[0]*(17-len(dgs))
    assert sum(degrees)==2*(1+e)
    tickets=2*comb(6,2)-e-sum(comb(d+2,2) for d in degrees)
    for twoiso in range(tickets+1):
        for oneiso in range(tickets-twoiso+1):
            twoend=tickets-twoiso-oneiso
            if not e and (oneiso or twoend):continue
            ab=2*twoiso+oneiso
            for bb in range((min(4,oneiso) if e else 0)+1):
                assert ab+bb<=2*tickets
                for n_cap in range(2+e):
                    aa=6-2*e+n_cap
                    gmax[e]=max(gmax.get(e,0),(aa+ab+bb)//2)
assert gmax=={0:12,1:7}
print('PASS marked local path/caps and strict defect shells',dict(counts))
print('PASS raw123 matching/edge correction',sorted(hist.items()),'global upper by e',gmax)
