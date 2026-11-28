#!/usr/bin/env python3
"""Check the nonenumerating spectral split and directed-cut sign."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from random import Random

latent=list(product((-1,1),repeat=3))
points=[((2+a*b)*z,a,b) for z,a,b in latent]
n=len(points)
P=range(3)
sets=[frozenset(),frozenset({1}),frozenset({2}),frozenset({1,2}),frozenset(P)]

def mat(f,d=n):
    return [[F(f(i,j)) for j in range(d)] for i in range(d)]

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def mul(A,B):
    return [[dot(a,b) for b in zip(*B)] for a in A]

def mv(A,x):
    return [dot(a,x) for a in A]

def projector(U):
    groups=defaultdict(list)
    for i,w in enumerate(points):
        groups[tuple(w[j] for j in sorted(U))].append(i)
    info={i:inds for inds in groups.values() for i in inds}
    return mat(lambda i,j:F(1,len(info[i])) if j in info[i] else 0)

def kernel(T):
    a=[r[:] for r in T]
    piv=[]
    for j in range(n):
        k=next((i for i in range(len(piv),len(a)) if a[i][j]),None)
        if k is None:
            continue
        z=len(piv)
        a[z],a[k]=a[k],a[z]
        b=a[z][j]
        a[z]=[x/b for x in a[z]]
        for i in range(len(a)):
            if i!=z and a[i][j]:
                b=a[i][j]
                a[i]=[x-b*y for x,y in zip(a[i],a[z])]
        piv.append(j)
    out=[]
    for f in range(n):
        if f not in piv:
            z=[F(i==f) for i in range(n)]
            for i,p in enumerate(piv):
                z[p]=-a[i][f]
            out.append(z)
    return out

pp={U:projector(U) for U in sets}
pairs=0
for A,B in product(sets,repeat=2):
    assert mul(pp[A],pp[B])==pp[A&B]
    pairs+=1

ds=[{0},{0,1},{0,2}]
gen=[pp[frozenset(P)-L] for L in ds]
poly=[((),[],mat(lambda i,j:i==j))]
n_tests=0
for J in gen:
    new=[]
    for sig,T,E in poly:
        for bit in (0,1):
            U=T+[[v-bit*(i==j) for j,v in enumerate(row)] for i,row in enumerate(J)]
            B=kernel(U)
            n_tests+=1
            if B:
                new.append((sig+(bit,),U,B))
    poly=new
ss={}
for sig,T,B in poly:
    K=frozenset(i for i,t in enumerate(sig) if t==0)
    for U in sets:
        assert all(mv(pp[U],v)==([x*(K<=U) for x in v]) for v in B)
    ss[K]=B
assert {tuple(sorted(k)):len(v) for k,v in ss.items()}=={
    ():1,(1,):1,(2,):1,(1,2):1,(0,1,2):4}

g=[F(x[0]*x[0],5) for x in points]
comp={}
for K,B in ss.items():
    # Bases are not assumed orthogonal. The following solves a Gram system
    # by in-place vector orthogonalization for this independent finite check.
    H=[]
    for v in B:
        r=v[:]
        for u in H:
            s=dot(r,u)/dot(u,u)
            r=[x-s*y for x,y in zip(r,u)]
        assert dot(r,r)
        H.append(r)
    comp[K]=sum(dot(g,v)**2/dot(v,v) for v in H)/n
assert {tuple(sorted(k)):v for k,v in comp.items() if v}=={():1,(1,2):F(16,25)}

Iset=[frozenset(P)-A for A in sets]
rng=Random(59)
cost=F(16,25)
cutchecks=0
for _ in range(160):
    m=[F(rng.randrange(-13,14),rng.randrange(1,8)) for i in P]
    coefficients=[m[0]-1-cost,m[1]-1,m[2]-1]
    src,aux,sink=4,3,5
    edges=[]
    for i,c in enumerate(coefficients):
        edges.append((i,sink,c) if c>=0 else (src,i,-c))
    edges.append((aux,sink,cost))
    M=1+sum(w for _,_,w in edges)
    edges.extend((i,j,M) for i,j in [(1,0),(2,0),(1,aux),(2,aux)])
    def cap(S):
        return sum(w for i,j,w in edges if i in S and j not in S)
    fmin=min(cap({src}|{i for i,bit in enumerate(bits) if bit})
             for bits in product((0,1),repeat=4))
    def energy(I):
        return len(I)+cost*(I=={0})
    bmin=min(sum(m[j] for j in I)-energy(I) for I in Iset)
    assert fmin==bmin-sum(c for c in coefficients if c<0)
    cutchecks+=1
print("projection products / rank splits / spectral pieces / exact cut panels:",pairs,n_tests,len(poly),cutchecks)
