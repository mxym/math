#!/usr/bin/env python3
"""Exact toy-grid checks for the wrapped Gaussian comparison frontier."""
from fractions import Fraction
from itertools import product
from random import Random


def mul(A,v):
    return tuple(sum(x*y for x,y in zip(a,v)) for a in A)


def norm(v):
    return sum(x*x for x in v)


def centered(v,q):
    t=q//2
    return tuple((x+t)%q-t for x in v)


def axes(n):
    return tuple(tuple(int(j==i) for j in range(n)) for i in range(n))


def critical_set(T,q):
    d=len(T)
    rows=[]
    for w in product(range(-(q//2),q//2+1),repeat=d):
        if any(w):
            k=centered(mul(T,w),q)
            rows.append((Fraction(norm(k),norm(w)),k,w))
    beta=max(r[0] for r in rows)
    return beta,{(k,w) for b,k,w in rows if b==beta},len(rows)


def affine_fixtures():
    A=((1,1,1,0),(1,0,0,0),(0,1,0,0),(0,0,0,1))
    B=((1,0,-1,-1),(1,1,0,-1),(1,1,1,0),(0,1,1,1))
    E=axes(4)
    def expected(T,m):
        return {(mul(T,w),w) for e in E[:m]
                for w in (e,tuple(-x for x in e))}
    def check_forbidden(T,critical,w):
        k=mul(T,w)
        assert k==centered(k,3) and (k,w) not in critical
    beta,crit,r=critical_set(A,3)
    assert beta==2 and crit==expected(A,2)
    check_forbidden(A,crit,(1,-1,0,0))
    phases=0
    for p,q in product(range(-3,4),repeat=2):
        if not (p or q):
            continue
        w=(p,q,0,0)
        k=(p+q,p,q,0)
        if k!=centered(k,3):
            continue
        if (k,w) in crit:      # exact real part of the paired eighth-root phases
            assert (p-q)%8 in (1,7)
        else:
            assert (p-q)%8 in (2,6)
        phases+=1
    assert phases==6
    beta,crit,s=critical_set(B,3)
    assert beta==3 and crit==expected(B,4)
    for i in range(3):
        check_forbidden(B,crit,tuple(x-y for x,y in zip(E[i],E[i+1])))
    check_forbidden(B,crit,(1,0,0,1))
    return r+s,phases,len(crit)


def alias_gaps():
    tally=0
    for q in range(3,22,2):
        for x,j in product(range(-(q//2),q//2+1),range(-6,7)):
            if j:
                assert (x+q*j)**2-x*x>=q
                tally+=1
    return tally


def nonaffine_support():
    rng=Random(96396)
    d=2
    H=tuple(product(range(-1,2),repeat=d))
    samples=[]
    for _ in range(90):
        pi=list(H)
        rng.shuffle(pi)
        ratios=[]
        transf=0
        for u in H:
            if not any(u):
                continue
            for v in H:
                h=[0,0,0]
                for x,y in zip(H,pi):
                    h[(sum(a*b for a,b in zip(v,x))-sum(a*b for a,b in zip(u,y)))%3]+=1
                if len(set(h))>1:  # nonzero at a primitive cube root
                    assert any(v)
                    ratios.append(Fraction(norm(v),norm(u)))
                    transf+=1
        samples.append((max(ratios),transf))
    assert any(a==2 for a,_ in samples)
    return len(samples),sum(b for _,b in samples)


if __name__=="__main__":
    print("PASS critical affine directions and exact eight-root moments:",affine_fixtures())
    print("PASS centered alias gaps:",alias_gaps())
    print("PASS pullback support over the synthetic nonaffine grids:",nonaffine_support())
