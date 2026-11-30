#!/usr/bin/env python3
"""Exact finite public-frame fixtures. No cryptographic samples or parameters."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import product
from math import gcd, prod


def power_support(x, q, e=None):
    e = 1 if e is None else e
    y = pow(x, q.bit_length()+1, q)
    c = next(c for c in range(q) if (c*y*y-y)%q == 0)
    f = c*y%q
    assert f*f%q == f and (1-e)*f%q == 0
    return f


def coker_support(mat, q, e=1):
    d, r = len(mat), len(mat[0])
    group = sorted({e*x%q for x in range(q)})
    image = set()
    for u in product(group, repeat=d):
        image.add(tuple(sum(u[i]*mat[i][j] for i in range(d))%q for j in range(r)))
    f=0
    for x in group:
        if all(tuple(x if i==j else 0 for i in range(r)) in image for j in range(r)):
            f=(e-(e-f)*(e-power_support(x,q,e)))%q
    return f, len(image)


def rows(b,c):
    return tuple(tuple(u)+tuple(v) for u,v in zip(b,c))


def tuple_to_col(t):
    return tuple((v,) for v in t)


def patch_fixtures():
    count = 0
    for q,b,d in [(6,((),()),2),(12,((),()),2),
                  (6,((2,),(3,)),2),(12,((2,),(3,)),2),
                  (30,((),),1)]:
        vals=list(product(range(q),repeat=d))
        ff={c:coker_support(rows(b,tuple_to_col(c)),q)[0] for c in vals}
        targets={c for c in vals if ff[c]==1}
        by_status=defaultdict(Counter)
        for a,b_ in product(vals,repeat=2):
            f=ff[a]
            g=(1-f)*ff[b_]%q
            assert f*g%q==0
            output=tuple((f*x+g*y)%q for x,y in zip(a,b_))
            if (f+g)%q!=1:
                continue
            assert output in targets
            assert all((f*(x-y))%q==0 for x,y in zip(output,a))
            by_status[(f,g)][output]+=1
        assert by_status
        for law in by_status.values():
            assert set(law)==targets and len(set(law.values()))==1
            count+=1
    return count


def toy_rank_counts():
    count=0
    for q,fields in ((4,((2,2),)),(6,((2,1),(3,1))),
                     (8,((2,3),)),(12,((2,2),(3,1)))):
        for bb in (None,(1,0),(2,3)):
            if bb is not None and gcd(q,*bb)!=1:
                continue
            valid=0
            d=k=2
            s=0 if bb is None else 1
            for cc in product(range(q), repeat=d*(k-s)):
                if bb is None:
                    a,b,c,d_ = cc
                else:
                    a,c = bb; b,d_=cc
                v=(a*d_-b*c)%q
                e=power_support(v,q)
                for p,h in fields:
                    assert e%(p**h)==int(v%p!=0)
                valid+=(e==1)
            expected=prod(prod(1-Fraction(p**i,p**d) for i in range(s,k))
                          for p,h in fields)
            assert Fraction(valid,q**(d*(k-s)))==expected
            count+=1
    return count


def dice_caps():
    count=0
    for n in range(2,39):
        active=[(1,0)]
        for t in range(1,12):
            pending=[]
            returns=Counter()
            for v,c in active:
                for bit in (0,1):
                    v1,c1=2*v,2*c+bit
                    if v1<n:
                        pending.append((v1,c1))
                    elif c1<n:
                        returns[c1]+=1
                    else:
                        pending.append((v1-n,c1-n))
            if returns:
                assert len(returns)==n and len(set(returns.values()))==1
            assert len(pending)==pow(2,t,n)
            assert set(c for _,c in pending)==set(range(len(pending)))
            active=pending
            count+=1
    return count


def cyclotomic_cubes():
    checks=0
    for m in range(1,83):
        for k in range(1,9):
            cube=0
            for p in (2,3,5,7,11,13,17,19,23,29,31):
                M=m
                while M%p==0:
                    M//=p
                f=1
                while (pow(p,f,M)-1)%M!=0:
                    f+=1
                phi=sum(gcd(i,M)==1 for i in range(1,M+1))
                F=p**f
                assert phi%f==0 and phi//f<=F-1
                a=1-prod(1-Fraction(1,F**j) for j in range(1,k+1))
                assert a<=min(Fraction(23,32),Fraction(1,F-1))
                cube+=phi//f*a**3
            assert cube<=2
            checks+=1
    return checks


if __name__ == "__main__":
    print("PASS exact value-independence at local status paths:",patch_fixtures())
    print("PASS Artin power supports and local completion probabilities:",toy_rank_counts())
    print("PASS fair-bit cap identities:",dice_caps())
    print("PASS cyclotomic cube bounds:",cyclotomic_cubes())
