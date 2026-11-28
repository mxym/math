#!/usr/bin/env python3
"""Exact growing convex window counterexamples and two-track saturation calculus."""
from fractions import Fraction
from random import Random

def W(j, v):
    return 2*j*v, j*j+j*v

def check_triangle(j):
    top=2*j*j
    T=1<<top
    S=0
    for v in range(j):
        lo,hi=W(j,v)
        assert 0<=lo<=hi<=top-j
        S+=(1<<(hi+1))-(1<<lo)
    assert W(j,j)==(top,top)
    assert 0<S<(1<<(top-j+2))
    assert Fraction(T,2*S)>Fraction(1,8)*(1<<j)
    # Base, long and short edge lengths are at most j^2,3j^2,2j^2.
    assert top**2+j*j<=9*j**4
    assert j**4+j*j<=4*j**4
    # Retain a range of box margins, with explicit integral class from origin.
    boxes=0
    for tau in (0,1,4,8,16,32,128):
        H=2*tau+4
        if H*S>=T:continue
        ordinary=H//2
        apex=Fraction(H+1,2)
        y=ordinary*S+apex*T
        assert y.denominator==1
        assert tau<=ordinary<=H-tau and tau<=apex<=H-tau
        # Every integral apex differs by >=1/2; total other shift <=HS/2.
        assert Fraction(T,2)>Fraction(H*S,2)
        boxes+=1
    return boxes

def check_slack(rng):
    A=((1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1))
    dot=lambda x,u:sum(a*v for a,v in zip(x,u))
    def off(u):return tuple(dot(a,u) for a in A)
    def plc(u, b):
        h=tuple(p-q for p,q in zip(b,off(u)))
        assert min(h)>=0
        return h
    def add(u,v):return tuple(a+b for a,b in zip(u,v))
    # Saturation generator: the diagonal relation is a cancellation of
    # X-2 and Y-2, whose individual legal boxes are too wide.
    G={ (0,0):-2, (1,0):1 }
    H={ (0,0):-2, (0,1):1 }
    D={ (1,0):1, (0,1):-1 }
    badge=lambda P:tuple(max(dot(a,u) for u in P) for a in A)
    level=tuple(max(x,y) for x,y in zip(badge(G),badge(H)))
    assert badge(D)!=level
    U=tuple(x-y for x,y in zip(level,badge(D)))
    assert min(U)>=0 and any(U)
    def lift(P,b,shift):
        return {(u,add(plc(u,b),shift)):c for u,c in P.items()}
    for _ in range(80):
        extra=tuple(rng.randrange(4) for a in A)
        lev=add(level,extra)
        left=lift(G,lev,(0,)*6)
        for key,val in lift(H,lev,(0,)*6).items():
            left[key]=left.get(key,0)-val
        left={k:v for k,v in left.items() if v}
        assert left==lift(D,badge(D),add(U,extra))
        # Shift compatibility, including negative exponents/offsets.
        v=(rng.randint(-20,20),rng.randint(-20,20))
        new=add(add(badge(D),off(v)),extra)
        for u in D:
            assert plc(add(u,v),new)==add(plc(u,badge(D)),extra)
    return 80

def main():
    count=sum(check_triangle(j) for j in range(2,32))
    cal=check_slack(Random(43))
    print("30 thick convex windows;",count,"exact inset obstructions;",cal,"slack saturation/translate identities PASS")

if __name__=="__main__":main()
