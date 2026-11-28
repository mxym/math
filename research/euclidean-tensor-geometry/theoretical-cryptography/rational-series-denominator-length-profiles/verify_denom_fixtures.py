#!/usr/bin/env python3
"""Independent rational-word lcms, clock normalization, and residue orbits."""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm


def dot(a,b):
    return sum((x*y for x,y in zip(a,b)), F(0))


def step(row, mat):
    return tuple(dot(row,c) for c in zip(*mat))


def diagonal(a,b):
    return ((a,0),(0,b))


def exact_values(A,u,v,n):
    rows = {tuple(u)}
    out = [dot(u,v).denominator]
    for _ in range(n):
        rows = {step(r,m) for r,m in product(rows,A)}
        out.append(lcm(*(dot(r,v).denominator for r in rows)))
    return out


def residue(x,m):
    x = F(x)
    return (x.numerator * pow(x.denominator,-1,m)) % m


def clock(A,u,v,B,a,b,basis,E):
    """Row coordinates can be scaled individually by a rational basis."""
    d=len(u)
    n=d*b
    X=[]
    for matrix in A:
        Q=[[F(0) for _ in range(n)] for _ in range(n)]
        for i in range(b):
            j=(i+1)%b
            fac=B**a if j==0 else 1
            for s,t in product(range(d),repeat=2):
                ss=i*d+s
                tt=j*d+t
                Q[ss][tt]=fac*matrix[s][t]*F(basis[tt],basis[ss])
        X.append(Q)
    U=tuple(u[i]*basis[i] if i<d else F(0) for i in range(n))
    V=tuple(F(E*v[i%d],basis[i]) for i in range(n))
    return X,U,V


def table(A,u,v,m):
    """Actual row-state sets, rather than matrix submodules."""
    A=[tuple(tuple(residue(x,m) for x in row) for row in Q) for Q in A]
    u=tuple(residue(x,m) for x in u)
    v=tuple(residue(x,m) for x in v)
    state=frozenset([u])
    seen={}
    G=[]
    while state not in seen:
        seen[state]=len(G)
        r=[sum(x*y for x,y in zip(row,v)) % m for row in state]
        G.append(gcd(m,*r))
        state=frozenset(
            tuple(sum(x*y for x,y in zip(row,c)) % m for c in zip(*Q))
            for row,Q in product(state,A))
    return G,seen[state]


def retrieve(G,t,n):
    return G[n if n<len(G) else t+(n-t)%(len(G)-t)]


def stripped(x,b):
    remaining=x
    while True:
        g=gcd(remaining,b)
        if g==1:
            return x//remaining
        remaining//=g


def tests():
    I=diagonal(1,1)
    fixtures=[
        ([((0,F(1,2)),(0,0)),((0,0),(1,0)),I],
         (1,0),(1,0),[(2,1,2,(1,1,1,2),1)],lambda n:2**(n//2)),
        ([diagonal(F(1,2),1),diagonal(1,F(1,3)),I],
         (1,1),(1,1),[(2,1,1,(1,1),1),(9,1,2,(1,1,1,3),3)],lambda n:6**n),
        ([diagonal(F(2,3),F(1,3)),I],
         (1,-1),(1,1),[(3,1,1,(1,1),1)],
         lambda n:3**(n-int(n>0 and n%2==0))),
        ([diagonal(2,1),I],
         (F(1,6),F(1,15)),(1,1),[(30,0,1,(30,30),30)],lambda n:30),
    ]
    checked=0
    far=0
    state_tables=0
    for A,u,v,parts,formula in fixtures:
        horizon=9
        raw=exact_values(A,u,v,horizon)
        for n,R in enumerate(raw):
            assert R==formula(n), (n,R,formula(n))
        for B,a,b,scales,E in parts:
            M=B**3
            T,U,V=clock(A,u,v,B,a,b,scales,E)
            G,t=table(T,U,V,M)
            state_tables+=len(G)
            for n,R in enumerate(raw):
                x=stripped(E,B)*B**(a*(n//b))
                vcheck=retrieve(G,t,n)
                assert x//gcd(x,vcheck)==stripped(R,B)
                checked += 1
            # For small B, test recurring residue exact at binary-sized indices
            # by replaying one phase; no giant denominator is constructed.
            for n in (2**128,2**129+1,2**200+2):
                phase=t+(n-t)%(len(G)-t)
                g=retrieve(G,t,n)
                assert 1<=g<=M and M%g==0 and retrieve(G,t,phase)==g
                assert (n-phase)%(len(G)-t)==0
                far+=1
    print(f"independent rational lcm components {checked}; residue states {state_tables}")
    print(f"period-table binary-index checks {far}")


if __name__ == "__main__":
    tests()
