#!/usr/bin/env python3
"""Exact finite arithmetic panels for fixed-size multiplication fibres."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb,prod

def weak_compositions(s,k):
    if k==1:
        yield (s,)
    else:
        for a in range(s+1):
            for x in weak_compositions(s-a,k-1):
                yield (a,*x)

def bin_index(n,p=5,q=4):
    # This is floor(log(n) / log(p/q)), computed without logarithms.
    a,b,j=1,1,0
    while a*p <= n*b*q:
        a,b,j=a*p,b*q,j+1
    return j

def pool():
    primes=(2,3,5)
    panels=assignments=preserved=0
    for k in (2,3,4):
        for totals in product(range(3),repeat=len(primes)):
            seen=Counter()
            lists=[]
            for rows in product(*(weak_compositions(m,k) for m in totals)):
                f=tuple(prod(p**row[j] for p,row in zip(primes,rows)) for j in range(k))
                tag=tuple(bin_index(a) for a in f[:-1])
                lists.append((f,tag))
                seen[tag]+=1
            choices=prod(comb(m+k-1,k-1) for m in totals)
            assert len(lists)==choices
            assert len({f for f,_ in lists})==choices
            weighted=Fraction(0)
            grouped=Fraction(0)
            for f,tag in lists:
                assert prod(f)==prod(p**m for p,m in zip(primes,totals))
                r=seen[tag]
                weighted+=Fraction(1,choices)
                # Reassignments within a bin stay in the upper box whenever the
                # initial factors have a rational margin (4/5)^(k-1).
                for g,tag2 in lists:
                    if tag==tag2:
                        H=tuple((a*5**(k-1)+4**(k-1)-1)//4**(k-1) for a in f)
                        assert all(b<=h for b,h in zip(g,H))
                        preserved+=1
            for r in seen.values():
                grouped+=Fraction(r,choices)
            assert grouped==weighted==1
            assignments+=choices
            panels+=1
    return panels,assignments,preserved

def valuation(n,p):
    t=0
    while n%p==0:
        n//=p
        t+=1
    return t

def transport(row,col):
    R=list(row)
    C=list(col)
    out=[]
    for i in range(len(R)):
        q=[]
        for j in range(len(C)):
            x=min(R[i],C[j])
            q.append(x)
            R[i]-=x
            C[j]-=x
        out.append(q)
    assert not any(R+C)
    return out

def equal_products():
    primes=(2,3,5,7)
    panels=[]
    for H in ((8,8),(3,5,8),(3,4,5,6)):
        k=len(H)
        group={}
        for x in product(*(range(1,h+1) for h in H)):
            group.setdefault(prod(x),[]).append(x)
        matrices=set()
        weight=Fraction()
        good=0
        for z,tups in group.items():
            weight+=Fraction(len(tups)**2,k**sum(z%p==0 for p in primes))
            for a,b in product(tups,repeat=2):
                entries=[[1]*k for _ in H]
                for p in primes:
                    M=transport([valuation(u,p) for u in a],[valuation(u,p) for u in b])
                    for i in range(k):
                        for j in range(k):
                            entries[i][j]*=p**M[i][j]
                assert tuple(prod(row) for row in entries)==a
                assert tuple(prod(col) for col in zip(*entries))==b
                mat=tuple(sum(entries,[]))
                assert mat not in matrices
                matrices.add(mat)
                good+=1
        assert good==sum(len(x)**2 for x in group.values())
        panels.append((H,len(group),good,weight.numerator,weight.denominator))
    return panels

if __name__=="__main__":
    print("pooled prime panels, assignments and rational-bin reallocations:",*pool())
    print("ordered equal-product margins and exact tilted weights:",equal_products())
