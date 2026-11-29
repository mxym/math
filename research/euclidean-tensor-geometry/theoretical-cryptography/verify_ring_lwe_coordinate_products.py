#!/usr/bin/env python3
"""Small supplied grids: masks/gcd, two-form reduction, and orbit counts."""
from collections import Counter
from itertools import combinations_with_replacement,product
from math import gcd,prod
from random import Random

rng=Random(151599)


def span(gs,q,N):
    C={(0,)*N}
    for g in gs:
        C={tuple((a+j*b)%q for a,b in zip(x,g)) for x in C for j in range(q)}
    return C


def blocks(C,gs,q,N):
    allmult=[a for a in product(range(q),repeat=N)
             if all(tuple(x*y%q for x,y in zip(a,g)) in C for g in gs)]
    edges={(i,j) for i in range(N) for j in range(i+1,N)
           if gcd(q,*(a[i]-a[j] for a in allmult))>1}
    masks={a for a in product((0,1),repeat=N)
           if all(tuple(x*y for x,y in zip(a,g)) in C for g in gs)}
    assert masks=={a for a in product((0,1),repeat=N)
                   if all(a[i]==a[j] for i,j in edges)}
    return edges,len(masks)


def factorfree():
    seen=0
    for q in (2,3,4,6,8,10,12):
        N=3
        for _ in range(10):
            gs=[tuple(rng.randrange(q) for i in range(N))
                for j in range(rng.randrange(1,5))]
            seen+=blocks(span(gs,q,N),gs,q,N)[1]
    gs=[(3,3,0),(0,2,2)]
    assert blocks(span(gs,6,3),gs,6,3)==({(0,1),(1,2)},2)
    return seen


def shift(v,p,n,ell):
    return tuple(t for i in range(ell) for t in
                 ((-v[(i+1)*n-1])%p,*v[i*n:(i+1)*n-1]))


def preserved(C,gs,mask):
    return all(tuple(a*b for a,b in zip(g,mask)) in C for g in gs)


def tests(n,ell):
    for z in range(1,2**(ell-1)):
        yield tuple((z>>i)&1 for i in range(ell) for j in range(n))
    for z in range(2**(ell-1)):
        yield tuple(((z>>i)+j)&1 for i in range(ell) for j in range(n))


def twokinds():
    seen=splits=0
    for p,n,ell,k,reps in ((2,2,2,1,32),(3,2,2,1,130),
                            (5,2,2,1,150),(2,4,2,1,100),
                            (2,4,3,2,24)):
        for ix in range(reps):
            gs=[]
            for i in range(k):
                a=tuple(rng.randrange(p) for j in range(n*ell))
                for j in range(n):
                    gs.append(a)
                    a=shift(a,p,n,ell)
            C=span(gs,p,n*ell)
            exhaustive=any(preserved(C,gs,m) for m in product((0,1),repeat=n*ell)
                           if m[0]==0 and any(m))
            short=any(preserved(C,gs,m) for m in tests(n,ell))
            assert exhaustive==short
            seen+=1
            splits+=short
    return seen,splits


def odd_counts():
    ans=[]
    for p in (3,5):
        n=2
        count=[0,0,0]
        for a in product(range(p),repeat=4):
            gs=[a,shift(a,p,2,2)]
            C=span(gs,p,4)
            row=(0,0,1,1)
            pe0=(1,0,1,0)
            pe1=(1,0,0,1)
            for i,m in enumerate((row,pe0,pe1)):
                count[i]+=preserved(C,gs,m)
        if p==3:
            assert count==[1+2*8,1+4*8,1+4*8]
        else:
            assert count==[(1+2*4)**2,1+6*4**2,1+6*4**2]
        ans.append(tuple(count))
    return ans


def f2mul(x,n,ell,s=1):
    mask=(1<<n)-1
    return sum((((x>>(i*n))<<s)&mask)<<(i*n) for i in range(ell))


def f2image(cols,n,ell):
    C={0}
    for c in cols:
        for j in range(n):
            b=f2mul(c,n,ell,j)
            if b not in C:
                C |= {v^b for v in C}
    return frozenset(C)


def f2type(C,n,ell):
    logs=[len({f2mul(x,n,ell,j) for x in C}).bit_length()-1 for j in range(n+1)]
    r=[logs[n-t-1]-logs[n-t] for t in range(n)]
    a=tuple(i for i in range(n+1)
            for z in range((r+[ell])[i]-([0]+r)[i]))
    assert len(a)==ell
    return a


def evenpart(x,n,ell):
    # pi^2 is in the even X-subring and X=1+pi.
    emask=sum(1<<j for j in range(0,n,2))
    omask=2*emask
    return sum((((x>>(i*n))&emask)^(((x>>(i*n))&omask)>>1))<<(i*n)
               for i in range(ell))


def orbit(a,n,ell):
    E=sum(max(0,x-y) for x,y in product(a,repeat=2))
    gl=lambda k:prod((2**k-2**i) for i in range(k))
    # Invertibility probabilities of the independent diagonal blocks:
    # (|GL(ell,2)|/2^(ell^2)) / prod_m(|GL(m,2)|/2^(m^2)).
    ms=tuple(Counter(a).values())
    num=(1<<(E+sum(m*m for m in ms)))*gl(ell)
    den=(1<<(ell*ell))*prod(gl(m) for m in ms)
    assert num%den==0
    return num//den


def ramified():
    out=[]
    for n,ell,k in ((2,2,2),(2,3,2),(4,2,2)):
        C={f2image(cols,n,ell)
           for cols in combinations_with_replacement(range(2**(n*ell)),k)}
        counts=Counter(f2type(x,n,ell) for x in C)
        graded=Counter(f2type(x,n,ell) for x in C
                       if all(evenpart(y,n,ell) in x for y in x))
        assert set(counts)=={a for a in combinations_with_replacement(range(n+1),ell)
                            if sum(i<n for i in a)<=k}
        for a,G in counts.items():
            assert G==orbit(a,n,ell)
            b=tuple(i//2 for i in a)
            want=0 if any(i%2 for i in a) else orbit(b,n//2,ell)
            assert graded[a]==want
        out.append((len(C),sum(graded.values()),len(counts)))
    return out


if __name__=="__main__":
    print("PASS gcd masks / two-kind reduction / odd counts / ramified orbits =",
          factorfree(),twokinds(),odd_counts(),ramified())
