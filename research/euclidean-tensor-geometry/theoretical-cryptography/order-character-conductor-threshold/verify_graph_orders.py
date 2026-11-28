#!/usr/bin/env python3
"""Brute fixed-conductor graph-order counts and exact metric extraction."""
from itertools import product, combinations
from random import Random

def verify(n,edges,p,c):
    a=c-1
    k=2*c-1
    mod=p**k
    pairs=list(combinations(range(n),2))
    ne=sorted(set(pairs)-set(edges))
    if not ne:
        return 0,0,0
    points=[set()]+[{i} for i in range(n)]+[set(ij) for ij in ne]
    exponents=[0]+[a]*n+[c]*len(ne)
    v=[[int(i in P) for P in points] for i in range(n)]
    w=[[int(set(ij)<=P) for P in points] for ij in ne]
    bas=[[1]*len(points)]+v+w
    # Independently invert the unscaled evaluation matrix by finite differences.
    def recover(vals):
        head=vals[0]
        linear=[x-head for x in vals[1:n+1]]
        quad=[vals[n+1+t]-head-linear[i]-linear[j] for t,(i,j) in enumerate(ne)]
        return [head]+linear+quad
    assert all(recover(x)==[int(i==j) for j in range(len(points))] for i,x in enumerate(bas))
    pexp=[p**b for b in exponents]
    scales=[tuple(p0*u for u in w) for p0,w in zip(pexp,bas)]
    # Recover multiplication constants from the explicit embedding, not the paper's
    # product cases. Compare the exhaustive character conditions below.
    table={}
    for i,j in combinations(range(len(bas)),2):
        co=recover([x*y for x,y in zip(scales[i],scales[j])])
        assert all(x%a0==0 for x,a0 in zip(co,pexp))
        cc=[(s,x//b) for s,(x,b) in enumerate(zip(co,pexp)) if x]
        if i==0:
            assert cc==[(j,1)]
        else:
            table[i,j]=cc
    for i in range(1,len(bas)):
        co=recover([x*x for x in scales[i]])
        assert all(x%a0==0 for x,a0 in zip(co,pexp))
        table[i,i]=[(l,x//b) for l,(x,b) in enumerate(zip(co,pexp)) if x]
    candidates=[y for y in range(mod) if (y*y-p**a*y)%mod==0]
    certain=[y for y in range(mod) if (y*y-p**c*y)%mod==0]
    got=0
    count=0
    complete=0
    for xs in product(candidates,repeat=n):
        count+=1
        if any(xs[i]*xs[j]%mod for i,j in edges):
            continue
        available=[tuple(y for y in certain if (p**(2*a-c)*y-xs[i]*xs[j])%mod==0) for i,j in ne]
        for ys in product(*available):
            t=(1,)+xs+ys
            complete+=1
            if all((t[i]*t[j]-sum(x*t[l] for l,x in rhs))%mod==0 for (i,j),rhs in table.items()):
                got+=1
    independent=sum(not any((mask>>i&1) and (mask>>j&1) for i,j in edges) for mask in range(1<<n))
    assert got==p**(a*n+(c-2)*len(ne))*independent
    return count,complete,len(table)

def digit_trials():
    # Exponent-weighting identity independently by enumerating original small
    # subsets and every subset of the physically cloned graphs.
    rng=Random(10255)
    cases=0
    for n in (1,2,3,4):
        for _ in range(4):
            E=[ij for ij in combinations(range(n),2) if rng.randrange(2)]
            r=2 if n>=3 else n+2
            X=(1<<r)-1
            coeff=[0]*(n+1)
            for mask in range(1<<n):
                if not any((mask>>i&1) and (mask>>j&1) for i,j in E):
                    coeff[mask.bit_count()]+=1
            closure=[(2**r-1)<<r*i for i in range(n)]
            total=sum(not any(mask&closure[i] and mask&closure[j] for i,j in E)
                      for mask in range(1<<(n*r)))
            assert total==sum(a*X**j for j,a in enumerate(coeff))
            if max(coeff)<X:
                assert all((total//X**j)%X==a for j,a in enumerate(coeff))
            cases+=1
    return cases

def main():
    rng=Random(717121)
    jobs=[]
    for n in (2,3,4):
        all_edges=list(combinations(range(n),2))
        for mask in range((1<<len(all_edges))-1):
            jobs.append((n,[ij for i,ij in enumerate(all_edges) if mask>>i&1],2,2))
    for p,c,n,tries in [(2,3,3,7),(2,4,2,2),(3,2,3,7),(5,2,2,2)]:
        for _ in range(tries):
            E=[ij for ij in combinations(range(n),2) if rng.randrange(2)]
            if len(E)==n*(n-1)//2:
                E.pop()
            jobs.append((n,E,p,c))
    n=x=y=0
    for args in jobs:
        a,b,c=verify(*args)
        n+=a; x+=b; y+=c
    print(f"hard boundary: {len(jobs)} explicit split orders, {n} tuple tests, {x} full assignments, {y} products")
    print(f"binary positional metric extraction: {digit_trials()} cloned graphs checked")
if __name__=="__main__":
    main()
