#!/usr/bin/env python3
"""Direct squarefree divisors versus compact polynomial Gram entries."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations
from math import gcd, prod
from random import Random


def nozero(f):
    return {k:v for k,v in f.items() if v}


def level(m,b):
    h=0
    while m%b==0:
        m//=b
        h+=1
    return m,h


def powers(m,b):
    while True:
        yield m
        if m%b:
            return
        m//=b


def direct(k,l,factors,b):
    acc=defaultdict(int)
    for size in range(len(factors)+1):
        for s in combinations(factors,size):
            acc[level(k*l//prod(s),b)]+=(-1)**size
    return nozero(acc)


def dot_direct(a,b):
    t=defaultdict(int)
    for (s,i),u in a.items():
        for (v,j),w in b.items():
            if s==v:
                t[i+j]+=u*w
    return nozero(t)


def sign_mob(x,primes):
    r=1
    for p in primes:
        if x%p==0:
            x//=p
            if x%p==0:
                return 0
            r=-r
    assert x==1
    return r


def compressed(k,l,F,k2,l2,G,b):
    out=defaultdict(int)
    for h,x in enumerate(powers(k*l,b)):
        for j,y in enumerate(powers(k2*l2,b)):
            g=gcd(x,y)
            u,v=x//g,y//g
            if l%u or l2%v:
                continue
            mu=sign_mob(u,F)*sign_mob(v,G)
            if not mu:
                continue
            w=gcd(gcd(l//u,l2//v),g)
            avail=[p for p in F if w%p==0 and (u*v)%p]
            c=1<<len(avail)
            if g%b==0:
                c-=1<<sum((g//b)%p==0 for p in avail)
            out[h+j]+=mu*c
    return nozero(out)


def eval_poly(poly,x):
    return sum(c*x**j for j,c in poly.items())


def rank(rows):
    core={}
    for v in rows:
        x=list(map(Fraction,v))
        for j,z in enumerate(x):
            if z:
                if j not in core:
                    core[j]=[y/z for y in x]
                    break
                x[j:]=[y-z*c for y,c in zip(x[j:],core[j][j:])]
    return len(core)


def gram_matrix(b, catalog, x):
    return [[eval_poly(compressed(*i,*j,b),x) for j in catalog] for i in catalog]


def mul_poly(f,g):
    h=defaultdict(int)
    for j,x in f.items():
        for k,y in g.items():
            h[j+k]+=x*y
    return nozero(h)


def main():
    rng=Random(8891523)
    panels=entries=0
    primes=(2,3,5,7,11,13,17)
    for b in (2,3,4,5,6,8,9,10,12,15,18,77):
        for _ in range(20):
            catalog=[]
            for j in range(4):
                fs=tuple(p for p in primes if rng.randrange(3)==0)
                l=prod(p**rng.randrange(1,4) for p in fs)
                k=rng.choice([1,2,3,4,5,6,7,8,9,10,12,18,25,2**22*b])
                catalog.append((k,l,fs))
            ds=[direct(*t,b) for t in catalog]
            for i,x in enumerate(catalog):
                for j,y in enumerate(catalog):
                    assert compressed(*x,*y,b)==dot_direct(ds[i],ds[j])
                    entries+=1
            roots=set(r for d in ds for r,h in d)
            for t in (1,2,3):
                frac=Fraction(1,t)
                direct_rows=[[sum(v*frac**h for (a,h),v in d.items() if a==r)
                              for d in ds] for r in roots]
                assert rank(direct_rows)==rank(gram_matrix(b,catalog,frac))
            panels+=1
    K=[(k,l,(l,)) for k in (2,3) for l in (2,3)]
    assert rank(gram_matrix(5,K,Fraction(1)))==4
    K=[(1,1,()),(1,6,(2,3))]
    g00=compressed(*K[0],*K[0],2)
    g01=compressed(*K[0],*K[1],2)
    g11=compressed(*K[1],*K[1],2)
    det=defaultdict(int,mul_poly(g00,g11))
    for j,z in mul_poly(g01,g01).items():
        det[j]-=z
    assert nozero(det)=={0:1,1:-2,2:1}
    assert rank(gram_matrix(2,K,Fraction(1)))==1
    assert rank(gram_matrix(2,K,Fraction(1,2)))==2
    known=tuple(n for n in range(3,174,2) if all(n%j for j in range(2,n)))
    l=prod(known)
    assert len(known)>=38
    g=compressed(1,l,known,1,l,known,2)
    assert g=={0:1<<len(known)}
    g=compressed(1,2*l,(2,)+known,1,2*l,(2,)+known,2)
    assert g=={0:1<<len(known),1:-(2<<len(known)),2:1<<len(known)}
    print("Direct versus compressed Gram panels / polynomial entries / rank evaluations / large compressed fixtures:",
          panels,entries,3*panels,2)
    print("Two explicit rank examples and exceptional polynomial:",[1,-2,1])


if __name__=="__main__":
    main()
