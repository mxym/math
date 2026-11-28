#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product

labs=((0,1,2,3),(0,0,1,1),(0,1,0,1),(0,1,1,0),(0,0,0,0))
r=(0,1,1,1,2)
def canon(e):
    q={};return tuple(q.setdefault(i,len(q)) for i in e)
def order(u,v):
    return canon(zip(labs[u],labs[v]))==labs[u]
I=range(len(r))
meet=[[next(w for w in I if labs[w]==canon(zip(u,v))) for v in labs] for u in labs]
join=[[next(w for w in I if order(i,w) and order(j,w)
             and all(order(w,z) for z in I if order(i,z) and order(j,z)))
       for j in I] for i in I]

def exponent_entropy(w,i):
    """exp(sum(w) * H(projection)), exactly rational."""
    d=sum(w); masses={}
    for x,l in zip(w,labs[i]):masses[l]=masses.get(l,0)+x
    z=d**d
    for a in masses.values():
        if a:z=F(z,a**a)
    return F(z)

near_panels=meet_tests=cross_tests=donor_tests=0
for w in product(range(4),repeat=4):
    if not sum(w):continue
    EH=[exponent_entropy(w,i) for i in I]
    vals={j:[EH[i]*F(2)**(j*r[i]) for i in I] for j in range(11)}
    minima={t:min(v) for t,v in vals.items()}
    for t in vals:
        a=vals[t]; mn=minima[t]
        for slack in range(3):
            inds=[i for i in I if a[i]<=mn*2**slack]
            near_panels+=1
            M=inds[0]
            for i in inds[1:]:M=meet[M][i]
            p1=F(1)
            for i in inds:p1*=a[i]/mn
            assert a[M]/mn<=p1
            meet_tests+=1
            if len({labs[M][i] for i in range(4) if w[i]})==sum(x>0 for x in w):
                assert EH[0]==EH[M] and EH[0]/mn<=p1
                donor_tests+=1
            for low in range(t):
                if 2*slack>=t-low:continue
                b=vals[low]; mb=minima[low]
                for V in I:
                    if b[V]>mb*2**slack:continue
                    for W in inds:
                        assert min(a)*min(b)<=b[join[V][W]]*a[meet[V][W]]
                        assert b[V]*a[W]>=b[join[V][W]]*a[meet[V][W]]*2**((t-low)*(r[W]-r[meet[V][W]]))
                        assert order(W,V)
                        cross_tests+=1
print("exact exponential guards/meet/cross/no-donor:",near_panels,meet_tests,cross_tests,donor_tests)
