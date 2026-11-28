#!/usr/bin/env python3
"""Rational jet splitting and reduced-only binary fans, independently."""
from fractions import Fraction as F
from itertools import product
from math import comb
from collections import defaultdict

def mul(a,b):
    z=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): z[i+j]+=x*y
    return tuple(z)
def rem(a,f):
    d=len(f)-1
    a=list(a)+[0]*max(0,d-len(a))
    for k in range(len(a)-1,d-1,-1):
        c=a[k]
        for j,x in enumerate(f):a[k-d+j]-=x*c
    return tuple(a[:d])
def times(a,b,f): return rem(mul(a,b),f)
def pow_poly(a,k):
    v=(F(1),)
    for j in range(k):v=mul(a,v)
    return v
def prod_polys(a):
    p=(F(1),)
    for f in a:p=mul(p,f)
    return p
def horner(a,x,f):
    v=(F(0),)
    for c in reversed(a):
        w=list(times(v,x,f));w[0]+=c;v=tuple(w)
    return v
def solve(A,b):
    a=[list(map(F,s))+[F(v)] for s,v in zip(A,b)]
    n=len(a)
    for k in range(n):
        i=next(i for i in range(k,n) if a[i][k])
        a[i],a[k]=a[k],a[i]
        a[k]=[x/a[k][k] for x in a[k]]
        for i in range(n):
            if i!=k and a[i][k]:a[i]=[x-a[i][k]*y for x,y in zip(a[i],a[k])]
    assert all(a[i][j]==int(i==j) for i,j in product(range(n),repeat=2))
    return tuple(a[i][-1] for i in range(n))

def check_jets(factors):
    def mark(k):
        z=[]
        for f,e in factors:
            for j in range(e):
                d=len(f)-1
                if k<j:z.extend((0,)*d)
                else:z.extend(comb(k,j)*x for x in rem((0,)*(k-j)+(1,),f))
        return tuple(z)
    m=prod_polys(pow_poly(f,e) for f,e in factors)
    sq=prod_polys(f for f,e in factors)
    d=len(m)-1
    basis=tuple(mark(k) for k in range(d))
    target=tuple(x for f,e in factors
                 for j in range(e) for x in (rem((0,1),f) if j==0 else (0,)*(len(f)-1)))
    # One nontrivial inverse plus one full-rank check on the rational basis.
    s=solve(tuple(zip(*basis)),target)
    assert not any(horner(sq,s,m))
    nil=tuple(a-b for a,b in zip(rem((0,1),m),s))
    v=(F(1),);E=max(e for f,e in factors)
    for k in range(E):
        assert any(v)
        v=times(v,nil,m)
    assert not any(v)
    assert all(not any(rem(nil,f)) for f,e in factors)
    return d

def check_fan(n):
    # Original star consists of one full central bag and n full leaves.
    s=("s",); old=[set(s+("z"+str(j),)) for j in range(n+1)]
    B=[]; edges=[]; payload={}
    def make(parent,bag):
        u=len(B);B.append(set(bag))
        if parent is not None:edges.append((parent,u))
        return u
    def recurse(parent, js):
        if len(js)==1:
            u=make(parent,old[js[0]])
            payload[u]=js[0]
        else:
            u=make(parent,s); k=len(js)//2
            recurse(u,js[:k]);recurse(u,js[k:])
    recurse(None,list(range(n+1)))
    C=defaultdict(list)
    for u,v in edges:C[u].append(v)
    ex=[b|{("T",v) for v in C[u]+[u]} for u,b in enumerate(B)]
    assert max(map(len,ex))<=5 and max(map(len,C.values()))<=2
    for u,v in edges: assert ex[u]&ex[v]=={"s",("T",v)}
    assert sum(1 for b in B if any(v!="s" for v in b))==n+1
    assert sorted(payload.values())==list(range(n+1))
    return len(edges)

def main():
    f=(-2,1); g=(1,0,1); h=(-2,0,0,1); r=(2,0,0,0,1)
    tests=[[(a,j)] for a in [f,g,h,r] for j in range(1,5)]
    tests+=[[(f,1),(g,2)],[(f,3),(h,1)],[(g,3),(h,2),(r,1)]]
    dims=[check_jets(ds) for ds in tests]
    edges=[check_fan(n) for n in range(1,19)]
    print(len(tests),"exact rational jet isomorphisms; largest dimension",max(dims),
          ";",len(edges),"reduced-only fans,",sum(edges),"separator checks PASS")
if __name__=="__main__":main()
