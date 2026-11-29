#!/usr/bin/env python3
"""Independent finite rank tests of decimation, repeated roots, and incidence."""
from itertools import combinations, combinations_with_replacement
from math import comb, gcd, lcm
from random import Random

def prime_factors(n):
    r=[]
    j=2
    while j*j<=n:
        if n%j==0:
            r.append(j)
            while n%j==0: n//=j
        j+=1
    if n>1: r.append(n)
    return r

def incidence(periods):
    res={}
    for i,n in enumerate(periods):
        for q in prime_factors(n):
            res[q]=res.get(q,0)|(1<<i)
    return res

def tau(inc,full):
    vals=sorted(set(inc.values()))
    for size in range(len(vals)+1):
        for cs in combinations(vals,size):
            x=0
            for c in cs:x|=c
            if x==full:return size
    return None

def gcd_patterns(nums):
    fac=[[n] if n>1 else [] for n in nums]
    limit=sum(n.bit_length() for n in nums)
    changes=0
    while True:
        vals=sorted({d for row in fac for d in row})
        found=next(((a,b,gcd(a,b)) for a,b in combinations(vals,2) if gcd(a,b)>1),None)
        if found is None: break
        a,b,g=found
        new=[]
        for row in fac:
            w=[]
            for x in row:
                w.extend((g,x//g) if x in (a,b) and g<x else (x,))
            new.append(w)
        assert sum(map(len,new))>sum(map(len,fac))
        changes+=1
        assert changes<=limit
        fac=new
    ans={}
    for i,row in enumerate(fac):
        u=1
        for x in row:
            ans[x]=ans.get(x,0)|(1<<i)
            u*=x
        assert u==nums[i]
    assert all(gcd(x,y)==1 for x,y in combinations(ans,2))
    return ans

def rank(columns,p):
    piv={}
    for c in columns:
        a=list(c)
        for j,x in enumerate(a):
            if x:
                if j in piv:
                    row=piv[j]
                    for k in range(j,len(a)):
                        a[k]=(a[k]-x*row[k])%p
                else:
                    y=pow(x,-1,p)
                    piv[j]=[v*y%p for v in a]
                    break
    return len(piv)

def finite_checks():
    panels=[
        (3,[2]),(3,[3,9]),(3,[2,3]),(3,[2,9]),(3,[6,4]),
        (3,[1,6]),(5,[4,10]),(5,[2,5,20]),(5,[4,5]),
        (7,[2,3,7]),(7,[14,21,6]),(7,[2,3,42]),(7,[3,9,6]),
        (13,[4,3]),(13,[6,4,12]),(13,[3,13,12]),
        (31,[6,10,15]),(31,[3,5,15]),(31,[2,15,6]),
        (31,[30]),(31,[1,30]),
    ]
    panels=[(p,S) for p,S in panels if (p-1)%strip(lcm(*S),p)==0]
    seen=checked=attained=exceptional=0
    for p,S in panels:
        L=strip(lcm(*S),p)
        roots=[x for x in range(1,p) if pow(x,L,p)==1]
        assert len(roots)==L
        inc=incidence(S)
        t=tau(inc,(1<<len(S))-1)
        d=5 if t is None else 2**t
        # For a fixed torsion coset, these are precisely the basis
        # columns at the written observation indices. Vary actual
        # Jordan profiles, not only sets of distinct eigenvalues.
        ns=[s*u for s in S for u in range(d)]
        co={(x,k):tuple(pow(x,n,p)*(comb(n,k) if n>=k else 0)%p for n in ns)
            for x in roots for k in range(d)}
        for m in range(1,d if t is not None else d+1):
            for rr in combinations_with_replacement(roots,m):
                bins={}
                cc=[]
                for x in rr:
                    k=bins.get(x,0)
                    bins[x]=k+1
                    cc.append(co[x,k])
                assert rank(cc,p)==m,(p,S,rr)
                checked+=1
        if t is not None:
            allp=set(inc)
            J=next(A for A in combinations(sorted(allp),t) if all(set(A)&set(prime_factors(s)) for s in S))
            good={1}
            for q in J:
                if q==p:continue
                z=next(x for x in roots if x!=1 and pow(x,q,p)==1)
                good|={x*z%p for x in good}
            cc=[co[x,k] for x in good for k in range(2 if p in J else 1)]
            assert len(cc)==d and rank(cc,p)<d
            attained+=1
            if t==1 and not any(q!=p and all(s%q==0 for s in S) for q in inc):
                assert L>=1 and all(sum(pow(x,s,p)==pow(y,s,p) for s in S)<len(S)
                                     for x,y in combinations(roots,2))
                exceptional+=1
        seen+=1
    return seen,checked,attained,exceptional

def strip(n,p):
    while n%p==0:n//=p
    return n

def gcd_checks():
    rng=Random(681992)
    cases=patterns=0
    for rep in range(200):
        nums=[]
        for i in range(rng.randrange(1,8)):
            n=1
            for q in (2,3,5,7,11,13,17,19):
                n*=q**(rng.randrange(1,6) if rng.randrange(4)==0 else 0)
            nums.append(n)
        x=gcd_patterns(nums)
        # Determine the truth from the generating small primes, not
        # by brute factorization of the (sometimes large) periods.
        y={sum((n%q==0)<<i for i,n in enumerate(nums)) for q in (2,3,5,7,11,13,17,19)}-{0}
        assert set(x.values())==y
        assert tau(x,(1<<len(nums))-1)==tau({j:v for j,v in enumerate(y)},(1<<len(nums))-1)
        cases+=1
        patterns+=len(y)
    return cases,patterns

if __name__=="__main__":
    print("Prime-field schedules / lower-order Jordan profiles / attained / characteristic exceptions:",*finite_checks())
    print("GCD-free schedules / distinct true incidence patterns:",*gcd_checks())
