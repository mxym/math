#!/usr/bin/env python3
"""Exact comparator label mass, code histogram, and small-bias checks."""
from fractions import Fraction as F
from itertools import product,permutations
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O")


def par(x):
    return x.bit_count()%2


def sp(p,q):
    return par((p[0]&q[1])^(p[1]&q[0]))


def pauli_product(p,q):
    v=p[0]^q[0],p[1]^q[1]
    j=((p[0]&p[1]).bit_count()+(q[0]&q[1]).bit_count()
          -(v[0]&v[1]).bit_count()+2*par(p[1]&q[0]))%4
    return v,j


def physical_mass(k,rows,b):
    # Backward rotations using only their exact Clifford symplectic action.
    q0=(2**(k+1)-1,0)
    inject=[(0,1<<i) for i in range(k+1)]
    check=[((r<<1)|(1<<(k+1+j)),b[j]) for j,r in enumerate(rows)]
    stop=(q0[0],1)
    assert all(sp(p,q)==0 for p,q in product(check,repeat=2))
    diag,e=pauli_product(stop,q0)
    assert diag==(0,1) and (e+1)%4==0
    axes=inject+check+[stop]
    num=0
    for mask in range(1<<len(axes)):
        q=q0
        for i,p in enumerate(axes):
            if mask>>i&1 and sp(p,q):
                q=q[0]^p[0],q[1]^p[1]
        num+=q[0]==0
    return F(num,1<<len(axes))


def codewords(k,rows,b):
    return [sum(par(r&x)^j for r,j in zip(rows,b)) for x in range(1<<k)]


def check_encoding(weights,k,t):
    J=k+3
    z=sum(2**(J*(t-w)) for w in weights)
    expected=[weights.count(w) for w in range(t+1)]
    assert [((z>>(J*(t-w)))%(1<<J)) for w in range(t+1)]==expected
    m=F(z,1<<(k+2+J*t))
    for d in range(t+1):
        low=F(1,1<<(k+2+J*d))
        if min(weights)<=d:
            assert m>=low
        else:
            assert m<=low/8


rng=Random(20261129)
for test in range(240):
    k=rng.randrange(5)
    t=rng.randrange(6)
    rows=[rng.randrange(1<<k) for _ in range(t)]
    b=[rng.randrange(2) for _ in range(t)]
    ws=codewords(k,rows,b)
    m=F(1,1<<(k+2))*sum(F(1,1<<w) for w in ws)
    assert physical_mass(k,rows,b)==m
    check_encoding(ws,k,t)

for n in (1,2,3):
    for graph in range(1<<(n*n)):
        edges=[(i,j) for i in range(n) for j in range(n) if graph>>(n*i+j)&1]
        weights=[]
        for s in range(1<<len(edges)):
            deg=0
            for r,(i,j) in enumerate(edges):
                if s>>r&1:
                    deg^=(1<<i)|(1<<(n+j))
            if deg==(1<<(2*n))-1:
                weights.append(s.bit_count())
        perm=sum(all(graph>>(n*i+p[i])&1 for i in range(n)) for p in permutations(range(n)))
        assert weights.count(n)==perm
        if weights:
            k=len(weights).bit_length()-1
            assert len(weights)==1<<k
            check_encoding(weights,k,len(edges))

# Tiny replay of the binary field-bias construction.
def gf(a,b):
    z=0
    while b:
        if b&1:
            z^=a
        b>>=1
        a<<=1
        if a&16:
            a^=19
    return z


def trace(a):
    t=a
    for _ in range(3):
        a=gf(a,a)
        t^=a
    assert t in (0,1)
    return t


for k in range(1,6):
    samples=[]
    for u,v in product(range(16),repeat=2):
        s,a=0,u
        for i in range(k):
            s|=trace(a)<<i
            a=gf(a,v)
        samples.append(s)
    for mask in range(1,1<<k):
        assert abs(sum((-1)**par(s&mask) for s in samples))<=16*(k-1)
    for _ in range(12):
        t=7
        rows=[rng.randrange(1<<k) for _ in range(t)]
        b=[rng.randrange(2) for _ in range(t)]
        def w(x):
            return F(1,1<<sum(par(r&x)^j for r,j in zip(rows,b)))
        U=sum(w(x) for x in range(1<<k))/(1<<k)
        S=sum(w(x) for x in samples)/len(samples)
        assert abs(U-S)<=F(k-1,16)
print("240 exact transvection masses; 530 bipartite parity graphs; relative and bias checks PASS")
