#!/usr/bin/env python3
"""Exact toy product/fiber/coin identities, no learning samples or schemes."""
from fractions import Fraction as F
from itertools import product
from random import Random
from math import prod


def sign_bound():
    rng=Random(812555)
    count=0
    for n in range(1,9):
        values=list(product((-1,1),repeat=n))
        for _ in range(60):
            den=rng.choice((16,28,256))
            dd=[F(rng.randrange(0,den//2+1),den) for _ in range(n)]
            S=sum(t*t for t in dd)
            tv=sum(abs(prod(1+t*v for t,v in zip(dd,x))-
                       prod(1-t*v for t,v in zip(dd,x))) for x in values)/(2**(n+1))
            assert tv*tv>=min(S,1)/144
            if S<=F(1,16):
                assert tv*tv>=S/4
            xs=[sum(t*x for t,x in zip(dd,y)) for y in values]
            assert sum(x*x for x in xs)==2**n*S
            assert sum(x**4 for x in xs)<=2**n*3*S*S
            count+=1
    return count


def add(g,h,m):
    return tuple((a+b)%m for a,b in zip(g,h))


def subgroup(m,gens):
    zero=(0,)*len(gens[0])
    seen={zero}
    todo=[zero]
    while todo:
        x=todo.pop()
        for y in gens:
            z=add(x,y,m)
            if z not in seen:
                seen.add(z);todo.append(z)
    return seen


def exact_product_projector():
    rng=Random(991)
    count=0
    # Four-point circle where one real harmonic is rational valued.
    cos=(1,0,-1,0)
    for n in range(1,6):
        xs=list(product(range(4),repeat=n))
        for _ in range(17):
            nn=rng.randrange(1,4)
            gens=[tuple(rng.randrange(4) for i in range(n)) for j in range(nn)]
            H=subgroup(4,gens)
            found=[i for i in range(n) if {h[i] for h in H}!={0}]
            for i in range(n):
                assert F(sum(cos[h[i]] for h in H),len(H))==int(i not in found)
            den=128
            b=[rng.randrange(1,4) for i in range(n)]
            P={x:prod(den+2*w*cos[t] for w,t in zip(b,x)) for x in xs}
            assert sum(P.values())==(4*den)**n
            mass=sum(abs(len(H)*P[x]-sum(P[add(x,h,4)] for h in H)) for x in xs)
            D=F(mass,2*len(H)*(4*den)**n)
            first=F(sum(abs(sum(b[i]*cos[x[i]] for i in found)) for x in xs),den*4**n)
            S=F(sum(b[i]**2 for i in found),den*den)
            assert abs(D-first)<=3*S
            assert D*D>=min(S,1)/1600
            assert D*D<=9*S
            count+=1
    return count


def common_mesh():
    # L=Z^2, L'=L+Z*(1/3,1/3),
    # common mesh basis ((1/(3m),1/(3m)),(0,1/m)).
    cases=0
    for m in range(2,11,2):
        M=3*m
        V=subgroup(M,[(1,1),(0,3)])
        H=subgroup(M,[(m,m)])
        assert len(V)==3*m*m and len(H)==3 and H<=V
        shift=(M//2,0)
        assert shift in V
        fibers={frozenset(add(v,h,M) for h in H) for v in V}
        assert len(fibers)==m*m and sum(map(len,fibers))==len(V)
        for T in fibers:
            assert frozenset(add(t,shift,M) for t in T) in fibers
            assert len(T)==3
            cases+=1
    return cases


if __name__=="__main__":
    print("PASS paired Bernoulli bounds:",sign_bound())
    print("PASS exact finite harmonic and subgroup projector cases:",exact_product_projector())
    print("PASS compatible mesh fibers:",common_mesh())
