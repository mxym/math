"""Exhaustive complementary-pair entropy and invariant-subspace comparisons."""
from functools import lru_cache
from itertools import product
from math import prod


@lru_cache(None)
def points(p,d):
    return tuple(product(range(p),repeat=d))


def sumv(a,b,t,p):
    return tuple((x+t*y)%p for x,y in zip(a,b))


def spaces(p,d):
    base=frozenset({(0,)*d})
    level={base}
    total=[base]
    for k in range(d):
        other=set()
        for L in level:
            for u in points(p,d):
                if u not in L:
                    other.add(frozenset(sumv(x,u,t,p) for x in L for t in range(p)))
        total+=list(other)
        level=other
    return total


def app(T,v,p):
    return ((T[0]*v[0]+T[1]*v[1])%p,(T[2]*v[0]+T[3]*v[1])%p)


def check(p):
    V=points(p,2)
    zz=(0,0)
    xaxis=frozenset(x+zz for x in V)
    yaxis=frozenset(zz+x for x in V)
    diag=frozenset(x+x for x in V)
    small=spaces(p,2)
    big=spaces(p,4)
    mats=list(points(p,4))
    inputs=[(T,) for T in mats]+[(mats[j],mats[-1-j]) for j in range(min(12,len(mats)))]
    checks=saturated=0
    for ts in inputs:
        blocks=[(xaxis,yaxis),(diag,yaxis),(diag,xaxis)]
        for T in ts:
            blocks.append((frozenset(x+app(T,x,p) for x in V),yaxis))
        inv={frozenset(x+y for x in L for y in L)
             for L in small if all(app(T,v,p) in L for T in ts for v in L)}
        got=set()
        for L in big:
            factors=[len(L&H)*len(L&K) for H,K in blocks]
            assert all(1<=f<=len(L) for f in factors)
            # Exponentiate the log-cardinality identity, with no numerics.
            metric=prod(factors)
            cap=len(L)**len(blocks)
            assert metric<=cap
            if metric==cap:
                got.add(L)
            checks+=1
        assert got==inv
        saturated+=len(got)
    return len(inputs),checks,saturated


if __name__=="__main__":
    for p in (2,3):
        print("prime / operator families / exact entropy tests / critical subspaces:",p,*check(p))
