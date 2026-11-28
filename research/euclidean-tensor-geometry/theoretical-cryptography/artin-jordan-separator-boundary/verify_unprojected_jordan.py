#!/usr/bin/env python3
"""Rank on the unprojected monomial basis and the exact block formula."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from random import Random

def rank(rows):
    basis={}
    for a in rows:
        a={i:F(v) for i,v in a.items() if v}
        while a:
            k=min(a); h=a[k]
            if k not in basis:
                basis[k]={i:v/h for i,v in a.items()}
                break
            for i,v in basis[k].items():
                t=a.get(i,0)-h*v
                if t:a[i]=t
                elif i in a:del a[i]
    return len(basis)
def rem(f,m):
    a=[F(f.get(k,0)) for k in range(max(f,default=0)+1)]
    d=len(m)-1
    a.extend([F(0)]*max(0,d-len(a)))
    for k in range(len(a)-1,d-1,-1):
        h=a[k]
        for j,g in enumerate(m):a[k-d+j]-=h*g
    return {k:v for k,v in enumerate(a[:d]) if v}
def mat(m,z):
    return [rem({k+u:v for k,v in z.items()},m) for u in range(len(m)-1)]
def apply(rows,u):
    a=Counter()
    for i,v in u.items():
        for k,w in rows[i].items():a[k]+=v*w
    return {i:w for i,w in a.items() if w}
def fixture(rows,w,K):
    n=len(w);d=len(rows);rho=rank(rows)
    assert rho>0 and all(not apply(rows,a) for a in rows)
    A=[]
    for mask,k in product(range(1<<n),range(d)):
        a=Counter({mask:-K})
        for j,c in enumerate(w):a[mask|1<<j]+=c
        A.append({b*d+i:q*v for b,q in a.items() if q
                  for i,v in rows[k].items()})
    assert all(not apply(A,a) for a in A)
    R=rank(A);N=sum(sum((v>>i&1)*x for i,x in enumerate(w))==K
                    for v in range(1<<n))
    assert R==rho*((1<<n)-N)
    B1=len(A)-2*R
    assert B1==(d-2*rho)*(1<<n)+2*rho*N
    return R,B1,N

def main():
    fixed=[mat((0,0,1),{1:1}),mat((0,0,0,0,1),{3:1}),
           mat((0,0,-1,1),{1:-1,2:1}),
           [{1:1},{},{3:1},{}]]  # last: Q[x,y]/(x^2,y^2), z=x
    a=Random(99821);c=0;z=0
    for rows in fixed:
        for n in (2,3,4,5):
            w=[a.randrange(1,18) for _ in range(n)]
            for K in (0,w[0]+w[-1],sum(w)+1):
                _,_,v=fixture(rows,w,K);c+=1;z+=v
    assert z>0 and len(set(rank(rows) for rows in fixed))>1
    print(c,"unprojected multiplication-rank panels,",len(fixed),
          "fixed separator algebras, square-zero and block counts PASS")
if __name__=="__main__":main()
