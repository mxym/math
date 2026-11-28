#!/usr/bin/env python3
"""Exact small finite tests for the nonuniform image-type comparison proof."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod

def xweight(x): return sum(bool(c) for c in x)

def subgroup(gens,d,n):
    return {x for t in product(range(n),repeat=len(gens))
            for x in [tuple(sum(u*g[j] for u,g in zip(t,gens))%n for j in range(d))]}

def rows(d,n):
    for row in product(range(n),repeat=d):
        mu=prod(F(1,n)*(1-F(1,2+(j%2)))+(F(1,2+(j%2)) if x==(j+1)%n else 0)
                for j,x in enumerate(row))
        yield row,mu

def dot(x,y,n):return sum(u*v for u,v in zip(x,y))%n

def all_density():
    maps=evals=0
    for p,e,sets in ((2,1,[((0,0),),((1,0),),((1,1,1,1),),((1,1,0),(0,1,1)),((1,0,0),(0,0,1))]),
                     (3,1,[((1,0),),((1,2),),((1,1,2,2),),((1,2,1),(2,1,0))]),
                     (2,2,[((0,0),),((2,0),),((1,2),),((2,2,2),),((1,2,1),(0,2,2)),
                            ((2,1,3),(2,2,0)),((1,0),(0,1))]),
                     (2,3,[((4,0),),((2,4),),((1,1),(0,2)),((2,4,4),),((4,2,1),)])):
        n=p**e
        beta=F(1,2)
        gamma=(1-F(1,p))*(1-beta)
        for gens in sets:
            d=len(gens[0])
            H=subgroup(gens,d,n)
            R=list(rows(d,n))
            if len(H)>1:
                minw=min(xweight(x) for x in H if any(x))
            else:minw=0
            # Record a restricted row by its values on generators, not on ambient points.
            laws=Counter()
            unif=Counter()
            for row,m in R:
                y=tuple(dot(row,x,n) for x in gens)
                laws[y]+=m
                unif[y]+=1
            assert sum(laws.values())==1 and len(laws)==len(H)
            for y,w in laws.items():
                assert F(unif[y],n**d)==F(1,len(H))
                assert abs(len(H)*w-1)<=(len(H)-1)*beta**minw
                maps+=1
            for x in H:
                if not any(x):continue
                z=Counter()
                for row,m in R:z[dot(row,x,n)]+=m
                image={dot(row,x,n) for row,_ in R}
                assert set(z)==image and len(image)>=p
                assert z[0]<=F(1,len(image))+(1-F(1,len(image)))*beta<=1-gamma
                evals+=1
    return maps,evals

def canonical(v,q):
    a=next(c for c in v if c)
    return tuple(c*pow(a,-1,q)%q for c in v)

def pair_zero():
    cases=Counter()
    for q,n,w in ((2,6,2),(3,4,2),(3,5,2),(2,7,3)):
        beta=F(1,2)
        R=list(rows(n,q))
        atlas={canonical(x,q) for x in product(range(q),repeat=n) if xweight(x)>=2*w}
        single={x:sum(p for a,p in R if dot(a,x,q)==0) for x in atlas}
        for x,v in single.items():
            assert abs(q*v-1)<=(q-1)*beta**xweight(x)
        for x,y in combinations(sorted(atlas),2):
            directions={canonical(tuple((a*u+b*v)%q for u,v in zip(x,y)),q)
                        for a,b in product(range(q),repeat=2) if a or b}
            thin={z for z in directions if xweight(z)<w}
            assert len(directions)==q+1 and len(thin)<=1
            value=sum(p for a,p in R if dot(a,x,q)==dot(a,y,q)==0)
            full=(1+(q-1)*sum(beta**xweight(z) for z in directions))/q**2
            coarse=(1+(q-1)*beta+(q*q-q)*beta**w)/q**2 if thin else (1+(q*q-1)*beta**w)/q**2
            assert value<=full<=coarse
            cases[len(thin)]+=1
    assert cases[0]>0 and cases[1]>0
    return cases[0],cases[1]

def intervals():
    local=whole=0
    # The numerical bases satisfy a>1/2 and 2*a*b<1.
    a=F(3,5);b=F(3,4);rho=2*a*b
    for length in range(1,6):
        for ws in product((3,7,15,42),repeat=length):
            clock=sum(F(1,2**m) for m in ws)
            prob=F(1)
            recursive=F(0)
            for m in ws:
                recursive+=b**m*prob
                prob=a**m+b**m*prob
            expansion=sum(b**sum(ws[:i]) for i in range(1,len(ws)+1))
            for L in range(1,len(ws)):
                rhs=F(0)
                for j in range(len(ws)-L):
                    u=min(ws[j:j+L+1])
                    s=sum(ws[j+1:j+L+1])
                    term=a**ws[j]*b**s
                    charge=F(1,2**u)*rho**(3*L)
                    slots=sum(F(1,2**m) for m in ws[j:j+L+1])
                    assert term<=F(1,2**u)*rho**s<=charge<=slots*rho**(3*L)
                    expansion+=term
                    rhs+=charge
                    local+=1
                assert rhs<=(L+1)*clock*rho**(3*L)
            assert expansion==recursive
            whole+=1
    return local,whole

def small_bad_fixture():
    # A genuinely bad starting embedding can have a very nonuniform drop probability.
    row=list(rows(3,2))
    x=(1,0,0)
    u=sum(p for a,p in row if dot(a,x,2)==0)
    assert u==F(1,4)
    assert u**10==F(1,4**10) and abs(u**10-F(1,2**10))>F(1,2**11)
    p=F(1,4)
    assert p*(1-(1-p)**2)==F(7,64)
    assert 2*p*(1-p)*p+p*p*2*p*(1-p)==F(15,128)

if __name__=="__main__":
    small_bad_fixture()
    print("PASS: exact restricted-row densities and ideal evaluations:", *all_density(),flush=True)
    print("PASS: dense-pair zero tests (no thin direction / one):",*pair_zero(),flush=True)
    print("PASS: interval charges / whole unequal-width lists:",*intervals(),flush=True)
