#!/usr/bin/env python3
"""Bounded finite checks for the supplied common-label TV theorem."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product

def compositions(n,k):
    if k == 1:
        yield (n,)
    else:
        for i in range(n+1):
            for t in compositions(n-i,k-1):
                yield (i,)+t

def analytic_counts(h,k,m):
    a,b = divmod(h,k)
    return (k-b)*a**m+b*(a+1)**m

def uniform_checks():
    checks=0
    for m in range(2,6):
        for k in range(1,6):
            for h in range(13):
                alts=list(compositions(h,k))
                for t in (F(0), F(1,7), F(1,2), F(6,7)):
                    best=min((x[0]+t)**m+sum(a**m for a in x[1:]) for x in alts)
                    a=h//k
                    assert best == analytic_counts(h,k,m)+(a+t)**m-a**m
                    for q in range(max(k+1,h+1),20):
                        h0=max(j for j in range(q+1) if analytic_counts(j,k,m)<=q)
                        a0=h0//k
                        V=a0**m+q-analytic_counts(h0,k,m)
                        closed=(h<h0 or h==h0 and (a0+t)**m<=V)
                        assert (best<=q) == closed
                        checks+=1
    assert analytic_counts(4,3,2)==6 and analytic_counts(5,3,2)==9
    return checks

def triple_checks():
    counts=[0,0]
    for k in (2,3):
        for B in range(9,25):
            allowed=tuple(x for x in range(1,B) if 4*x>B and 2*x<B)
            for a in combinations_with_replacement(allowed,3*k):
                if sum(a)!=k*B: continue
                def triple_partition(a):
                    if not a: return True
                    for j,l in combinations(range(1,len(a)),2):
                        if a[0]+a[j]+a[l]==B:
                            if triple_partition(tuple(a[i] for i in range(1,len(a)) if i not in (j,l))):
                                return True
                    return False
                yes=triple_partition(a)
                if counts[yes]>=48: continue
                counts[yes]+=1
                # Distinct independent criterion: partition minimizing
                # sum of root-load powers of full heavy mass (7).
                for m in (2,3,4):
                    p=[F(ai,B)**m/k for ai in a]
                    dust=(1-sum(p))/(4**m*k)
                    assert p and 0<dust<min(p) and sum(p)<1
                    best=None
                    for bins in product(range(k),repeat=len(a)-1):
                        b=[a[0]]+[0]*(k-1)
                        for j,ai in zip(bins,a[1:]):
                            b[j]+=ai
                        val=sum(x**m for x in b)
                        if best is None or val<best: best=val
                    assert best>=k*B**m
                    assert (best==k*B**m)==yes
                if min(counts)>=48: return counts
    assert min(counts)>0
    return counts

def group_checks():
    checks=0
    for modulus in range(2,10):
        ds=[d for d in range(1,modulus+1) if modulus%d==0]
        for seq in product(ds,repeat=3):
            local=[tuple(range(0,modulus,d)) for d in seq]
            for cut in (1,2):
                left=defaultdict(list); right=defaultdict(list)
                for tup in product(*local[:cut]): left[sum(tup)%modulus].append(tup)
                for tup in product(*local[cut:]): right[sum(tup)%modulus].append(tup)
                I=set(left)&set(right)
                for c in range(modulus):
                    ans=[(l,r) for l in left for r in right if (l+r)%modulus==c]
                    if not ans: continue
                    assert len(ans)==len(I)
                    totals=[len(left[l])*len(right[r]) for l,r in ans]
                    assert min(totals)==max(totals)
                    checks+=1
    return checks

if __name__=="__main__":
    print("PASS",uniform_checks(),"uniform decisions;",
          triple_checks(),"3-PARTITION no/yes weighted fixtures;",
          group_checks(),"finite-group fibers")
