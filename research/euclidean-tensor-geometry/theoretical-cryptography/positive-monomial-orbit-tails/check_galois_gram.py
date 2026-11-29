#!/usr/bin/env python3
"""Exact Gram, correlated embeddings, and rational-kernel fixtures."""
from fractions import Fraction as F
from itertools import product
import random

# Nonabelian splitting field of X^3-2, basis a**i z**j,
# a=positive real cube root of 2, z=exp(2 pi i/3).
Z=(F(0),)*6
def scalar(x): return (F(x),)+Z[1:]
A=(F(0),F(0),F(1),F(0),F(0),F(0))
W=(F(0),F(1))+Z[2:]
def plus(x,y): return tuple(a+b for a,b in zip(x,y))
def scale(k,x): return tuple(k*a for a in x)
def mul(x,y):
    r=[F(0)]*6
    for i,j in product(range(6),repeat=2):
        if not x[i] or not y[j]: continue
        k,m=divmod(i,2); ell,n=divmod(j,2)
        tr,k=divmod(k+ell,3); m=(m+n)%3
        c=x[i]*y[j]*(2**tr)
        if m<2: r[2*k+m]+=c
        else:
            r[2*k]-=c
            r[2*k+1]-=c
    return tuple(r)
def power(x,n):
    a=scalar(1)
    for _ in range(n): a=mul(a,x)
    return a
def total(xs):
    r=Z
    for x in xs:r=plus(r,x)
    return r

automorphisms=tuple(product(range(3),(1,2)))
def auto(x,u,v):
    return total(scale(c,mul(power(A,i//2),power(W,(u*(i//2)+v*(i%2))%3)))
                 for i,c in enumerate(x) if c)
def conj(x):return auto(x,0,2)
def pair(x,y):
    orbit={(auto(x,u,v),auto(y,u,v)) for u,v in automorphisms}
    return scale(F(1,len(orbit)),total(mul(conj(a),b) for a,b in orbit))
def rank(rows):
    a=[list(r) for r in rows]
    r=0
    for j in range(len(a[0])):
        i=next((i for i in range(r,len(a)) if a[i][j]),None)
        if i is None: continue
        a[i],a[r]=a[r],a[i]
        d=a[r][j]; a[r]=[x/d for x in a[r]]
        for i in range(len(a)):
            if i==r: continue
            d=a[i][j]
            a[i]=[x-d*y for x,y in zip(a[i],a[r])]
        r+=1
    return r,a[:r]

def test():
    alpha2=mul(A,A)
    assert pair(A,A)==alpha2 and pair(A,scalar(1))==Z
    # Marginal averages multiplied are 0, not alpha^2.
    assert pair(A,auto(A,1,1))==scale(F(-1,2),alpha2)
    assert auto(auto(A,1,1),0,2)!=auto(auto(A,0,2),1,1)
    assert rank([[s[k] for s in [scalar(1),A]] for k in range(6)])[0]==2
    assert rank([[s[k] for s in [A,scale(F(-2,3),A)]] for k in range(6)])[0]==1
    atoms=[Z,scalar(1),scalar(-2),scalar(F(5,7))]
    atoms += [mul(power(A,j),power(W,k))
              for j,k in product((1,2),range(3))]
    # These terms have separate degree 1 or 3, while joint fields
    # between different roots can have degree 6.
    rng=random.Random(79)
    panels=pair_terms=rank_deficients=checked_coeffs=0
    for _ in range(40):
        d=rng.randrange(2,6)
        m=rng.randrange(1,4)
        atoms_rows=[]
        for i in range(m):
            row=[[rng.choice(atoms) for _ in range(rng.randrange(1,4))]
                 for j in range(d-1)]
            # Last column is rationally dependent, with stored
            # coefficient in a randomly chosen preceding column.
            anchor=rng.randrange(d-1)
            row.append([scale(F(3,5),x) for x in row[anchor]])
            if i:
                row[-1]=[scale(F(3,5),x) for x in row[fixed]]
            else: fixed=anchor
            atoms_rows.append(row)
        rows=[[total(z) for z in row] for row in atoms_rows]
        G=[]
        for i in range(d):
            grow=[]
            for j in range(d):
                pterms=[pair(a,b) for row in atoms_rows
                        for a in row[i] for b in row[j]]
                gij=total(pterms)
                whole=scale(F(1,6),total(
                    mul(conj(auto(row[i],u,v)),auto(row[j],u,v))
                    for row in rows for u,v in automorphisms))
                assert gij==whole and conj(gij)==gij
                pair_terms+=len(pterms)
                grow.append(gij)
            G.append(grow)
        rk,R=rank([[c[k] for c in row] for row in rows for k in range(6)])
        gk,S=rank([[c[k] for c in row] for row in G for k in range(6)])
        assert rk==gk and R==S
        for row in G:
            assert row[-1]==scale(F(3,5),row[fixed])
        for row in R:
            assert row[-1]==F(3,5)*row[fixed]
            checked_coeffs+=1
        rank_deficients+=1
        panels+=1
    return panels,pair_terms,rank_deficients,checked_coeffs

if __name__=="__main__":
    print("Nonabelian panels / joint pair terms / rational dependencies / echelon rows:",*test())
