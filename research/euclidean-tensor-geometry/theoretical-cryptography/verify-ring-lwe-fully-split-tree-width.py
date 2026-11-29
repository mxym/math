#!/usr/bin/env python3
"""Exact finite checks for split-ring coefficient cut-rank lemmas."""
from collections import Counter
from itertools import product
from math import comb


def rank(matrix, q):
    if not matrix or not matrix[0]:
        return 0
    a = [list(row) for row in matrix]
    r = 0
    for j in range(len(a[0])):
        row = next((i for i in range(r, len(a)) if a[i][j] % q), None)
        if row is None:
            continue
        a[r], a[row] = a[row], a[r]
        inv = pow(a[r][j] % q, -1, q)
        for i in range(r+1, len(a)):
            z = a[i][j]*inv % q
            if z:
                for k in range(j, len(a[0])):
                    a[i][k] = (a[i][k]-z*a[r][k]) % q
        r += 1
    return r


def fourier_checks():
    rank_rows=allocations=0
    for n,q in ((2,5),(4,17),(8,17)):
        roots=[x for x in range(1,q) if pow(x,n,q)==q-1]
        assert len(roots)==n
        b=[[pow(x,-j,q) for j in range(n)] for x in roots]
        masks=[tuple(j for j in range(n) if i>>j&1) for i in range(1<<n)]
        ranks={}
        for u in masks:
            for t in masks:
                r=rank([[b[i][j] for j in u] for i in t],q)
                assert n*r>=len(u)*len(t)
                ranks[t,u]=r
                rank_rows+=1
        if n>4:
            continue
        for ell in (2,3):
            for us in product(masks,repeat=ell):
                goal=min(n,sum(map(len,us)))
                best=0
                # Enumerate disjoint sets independently of the union-rank formula.
                for assignment in product(range(ell+1),repeat=n):
                    candidate=sum(z<ell for z in assignment)
                    if candidate<=best:
                        continue
                    ts=[tuple(j for j,z in enumerate(assignment) if z==i) for i in range(ell)]
                    if all(ranks[t,u]==len(t) for t,u in zip(ts,us)):
                        best=candidate
                        if best==goal:
                            break
                assert best==goal
                allocations+=1
    return rank_rows,allocations


def pivot_fails(raw,q):
    a=[list(row) for row in raw]
    fails=0
    while a:
        x=a[0][0]%q
        if not x:
            fails+=1
            a=[row[1:] for row in a[1:]]
        else:
            z=pow(x,-1,q)
            a=[[(a[i][j]-a[i][0]*a[0][j]*z)%q
                for j in range(1,len(a))] for i in range(1,len(a))]
    return fails


def pivots():
    count=0
    for q,r in ((3,2),(5,2),(3,3)):
        mats=product(range(q),repeat=r*r)
        for k,coeff in enumerate(mats):
            if r==3 and k%19:
                continue
            histogram=Counter()
            for d in product(range(q),repeat=r):
                a=[[(coeff[r*i+j]+(d[i] if i==j else 0))%q for j in range(r)] for i in range(r)]
                f=pivot_fails(a,q)
                assert rank(a,q)>=r-f
                histogram[f]+=1
                count+=1
            assert all(histogram[f]==comb(r,f)*(q-1)**(r-f) for f in range(r+1))
    return count


def field_order():
    count=0
    for n in (1<<r for r in range(1,14)):
        for q in range(3,3001,2):
            f=1
            while pow(q,f,2*n)!=1:
                f*=2
            assert not n%f
            if f>=2:
                assert 2*(n//f)<=q+1
                count+=1
    return count


if __name__=="__main__":
    print("PASS exact Fourier rank and disjoint allocation:",fourier_checks())
    print("PASS independent diagonal-pivot counts:",pivots())
    print("PASS nonsplit dyadic factor arithmetic:",field_order())
