#!/usr/bin/env python3
"""Exact polyhedral shortest-witness and fixed-period boundary checks."""
from fractions import Fraction as Q
from itertools import combinations,product
from math import gcd
from random import Random


def dot(a,b):
    return sum(x*y for x,y in zip(a,b))


def det2(a,b,i,j):
    return a[i]*b[j]-a[j]*b[i]


def span2(a,b):
    return all(det2(a,b,i,j)==0 for i,j in combinations(range(len(a)),2))


def norm(v,rows):
    return max(abs(dot(a,v)) for a in rows)


def greedy(pairs):
    chosen=[]
    value=[]
    for h,v in sorted(pairs,key=lambda z:(z[0],z[1])):
        if not h:
            continue
        if not chosen or not span2(chosen[0],v):
            chosen.append(v)
            value.append(h)
        if len(chosen)==2:
            break
    return value,chosen


def independently_scan(pairs,limit):
    r1=r2=None
    for h in range(1,limit+1):
        W=[v for k,v in pairs if 0<k<=h]
        if not W:
            continue
        if r1 is None:
            r1=h
        if any(not span2(W[0],v) for v in W[1:]):
            r2=h
            break
    return [v for v in [r1,r2] if v is not None]


def run():
    rng=Random(385)
    families=eligible=minor_panels=0
    for t in range(1,13):
        for code in range(6):
            # A graph lattice with two independent columns before a
            # rank-one restriction on one of the parameter residues.
            U=(1,0,t+code)
            V=(0,1,2-t)
            rows=[(1,0,0),(0,1,0),(0,0,1),(code-2,1,(-1)**code)]
            r=1 if t%3==0 and code%2 else 2
            lim=max(norm(U,rows),norm(V,rows))
            pairs=[]
            # Coordinate bound is exact because the first two rows of
            # the frame are the identity and the norm dominates them.
            for a,b in product(range(-lim,lim+1),repeat=2):
                if r==1 and b:
                    continue
                v=tuple(a*x+b*y for x,y in zip(U,V))
                h=norm(v,rows)
                if h<=lim:
                    pairs.append((h,v))
            levels,chosen=greedy(pairs)
            assert levels==independently_scan(pairs,lim)
            assert len(levels)==r and levels==sorted(levels)
            assert [norm(v,rows) for v in chosen]==levels

            x=chosen[0]
            for _ in range(10):
                a,b=([rng.randrange(-12,13) for _ in U] for __ in range(2))
                k=rng.randrange(-8,9)
                v=[aa+k*bb for aa,bb in zip(a,b)]
                for i,j in combinations(range(3),2):
                    assert det2(x,v,i,j)==det2(x,a,i,j)+k*det2(x,b,i,j)
                    minor_panels+=1

            families+=1
            eligible+=len(pairs)

    gcd_panels=0
    for p in (1,2,4,6,10):
        for ell in (3,7,11,31):
            for m in range(1,105):
                u,v=p*m,p*(m+ell)
                q=gcd(u,v)
                primitive=(-v//q,u//q)
                assert gcd(*primitive)==1 and dot((u,v),primitive)==0
                actual=Q(max(map(abs,primitive)),2)
                want=Q(m+ell,2) if m%ell else Q(m+ell,2*ell)
                assert actual==want and u%p==v%p==0
                gcd_panels+=1

    print("variable rank/norm panels, exact vector tests, linear determinant identities:",
          families,eligible,minor_panels)
    print("two-parameter fixed-residue gcd panels:",gcd_panels)


if __name__=="__main__":
    run()
