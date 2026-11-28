#!/usr/bin/env python3
"""Check exact Jordan moment steering and state rounding with rational controls."""
from fractions import Fraction as F
from math import comb

def mv(A,x):
    return tuple(sum(a*b for a,b in zip(row,x)) for row in A)

def add(x,y):
    return tuple(a+b for a,b in zip(x,y))

def sub(x,y):
    return tuple(a-b for a,b in zip(x,y))

def inverse_unipotent(s):
    return tuple(tuple(0 if j<i else (-1)**(j-i) for j in range(s))
                 for i in range(s))

def solve(A,b):
    a=[list(map(F,row)) + [F(y)] for row,y in zip(A,b)]
    n=len(a)
    for k in range(n):
        p=next(i for i in range(k,n) if a[i][k])
        a[k],a[p]=a[p],a[k]
        q=a[k][k]
        a[k]=[x/q for x in a[k]]
        for i in range(n):
            if i!=k:
                q=a[i][k]
                a[i]=[x-q*y for x,y in zip(a[i],a[k])]
    return [row[-1] for row in a]

def observe(A,w):
    v=(0,)*len(A)
    for d in reversed(w):
        v=add(mv(A,v),d)
    return v

def cases(s,m,sgn,salt):
    T=tuple(tuple(sgn if (j==i or j==i+1) else 0 for j in range(s))
            for i in range(s))
    Ti=tuple(tuple(sgn*x for x in row) for row in inverse_unipotent(s))
    # Fixed disjoint rational subintervals around distinct centers.
    bins=[tuple(r for r in range(m)
                if abs(F(r,m)-F(l+1,s+1))<=F(1,4*(s+1)))
          for l in range(s)]
    prefix=[[sum((-1)**u*comb(m-r+u-1,u) for r in b) for b in bins]
            for u in range(s-1,-1,-1)]
    suffix=[[-sum(comb(r,u) for r in b) for b in bins]
            for u in range(s-1,-1,-1)]
    v=tuple((-1)**(salt+i)*(salt+i+1)*m**(s-i) for i in range(s))
    ap=solve(prefix,v)
    bs=solve(suffix,v)
    c=4*(1+max(map(abs,ap+bs)))
    v=tuple(F(t)/c for t in v)
    w=[(0,)*s for _ in range(2*m)]
    for j,b in enumerate(bins):
        for r in b:
            w[r]=(0,)*(s-1)+(sgn**(m-r)*ap[j]/c,)
            w[m+r]=(0,)*(s-1)+(sgn**r*bs[j]/c,)
    assert max(abs(t) for p in w for t in p)<F(1,2)
    st=[(0,)*s]
    for a in w:
        st.append(mv(Ti,add(st[-1],a)))
    assert st[m]==v and st[-1]==(0,)*s
    rounded=[tuple(round(x) for x in p) for p in st]
    digs=[sub(mv(T,rounded[i+1]),rounded[i]) for i in range(2*m)]
    H=(max(sum(map(abs,row)) for row in T)+1)//2
    assert max(abs(t) for p in digs for t in p)<=H
    assert observe(T,digs)==(0,)*s
    c_from_prefix=observe(T,digs[:m])
    for _ in range(m):
        c_from_prefix=mv(Ti,c_from_prefix)
    assert c_from_prefix==rounded[m]
    return 2*m, int(any(rounded[m]))

def main():
    panels=steps=nontrivial=0
    for s in range(1,6):
        for m in (24,35,48,63):
            for sgn in (-1,1):
                for a in (0,2,4):
                    n,nz=cases(s,m,sgn,a)
                    panels+=1
                    steps+=n
                    nontrivial+=nz
    print("exact steering panels / rounded time steps / nonzero cut interfaces:",
          panels,steps,nontrivial)

if __name__=="__main__":
    main()
