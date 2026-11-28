#!/usr/bin/env python3
"""Exact finite checks for Gaussian residue Markov embedding identities."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, prod

def sign(n):
    return 1 if n&1 else -1

def signed_aliases():
    checks=0
    cutoff=96
    for a,b in ((F(0),F(1,10)),(F(0),F(3,4)),(F(1,10),F(1,5)),
                (F(1,2),F(3,4)),(F(3,4),F(9,10)),(F(7,8),F(9,10))):
        B=[F(0)]+[(b**n/(1-b**(2*n))-a**n/(1-a**(2*n)))/n
                   for n in range(1,cutoff+1)]
        # Omitted aliases are bounded absolutely by twice the omitted
        # entire positive tail, including the order-two double count.
        t=cutoff+1
        err=2*b**t/(t*(1-b**(2*t))*(1-b))
        for q in range(2,28):
            c=[F(0)]*q
            for n,bn in enumerate(B[1:],1):
                c[n%q]+=sign(n)*bn
                c[-n%q]+=sign(n)*bn
            for r in range(1,q):
                assert sign(min(r,q-r))*c[r]>err
                checks+=1
    return checks

def add_res(x,y,q):
    return tuple((a+b)%q for a,b in zip(x,y))

def tidy(x):
    return {a:b for a,b in x.items() if b}

def expansions():
    checks=0
    for q,D in product(range(4,14),range(1,8)):
        z=(0,)*D
        L=Counter({z:-2*D})
        A2=Counter({z:4*D})
        W=set()
        for i in range(D):
            e=tuple(int(j==i) for j in range(D))
            d=tuple(-a%q for a in e)
            L[e]+=1;L[d]+=1
            A2[e]-=2;A2[d]-=2
            W.update((add_res(e,e,q),add_res(d,d,q)))
            for j in range(i):
                for u,v in product((1,-1),repeat=2):
                    A2[tuple(u%q if k==i else v%q if k==j else 0
                             for k in range(D))]+=1
                A2[z]+=4
                e2=tuple(int(k==j) for k in range(D))
                A2[e]-=2;A2[d]-=2;A2[e2]-=2
                A2[tuple(-a%q for a in e2)]-=2
        H2=Counter()
        for x,r in L.items():
            for y,s in L.items():
                H2[add_res(x,y,q)]+=F(r*s,2)
        df={x:A2[x]-H2[x] for x in A2.keys()|H2.keys()}
        expect={z:D,**{w:(-1 if q==4 else -F(1,2)) for w in W}}
        assert tidy(df)==expect
        assert sum(abs(a) for a in df.values())==2*D
        assert sum(H2[w] for w in W)==D
        checks+=1
    return checks

def collisions():
    checks=0
    for q in range(4,11):
        # Synthetic positive Fourier levels are powers of 1/2. Vary the
        # order of the second level to include an exact multiplicity collision.
        for D in range(1,5):
            for s in (3,4,5):
                def exp(k):
                    t=min(k,(-k)%q)
                    return t if t<2 else s+t-2
                first=second=pure=0
                for x in product(range(q),repeat=D):
                    E=sum(map(exp,x));m=sum(bool(k) for k in x)
                    if E==1:
                        assert m==1
                        first+=1
                    if E==s:
                        second+=1
                        if m==1:
                            assert 2 in x or (-2)%q in x
                            pure+=1
                        else:
                            assert m==s and set(x)<= {0,1,(-1)%q}
                assert first==2*D and pure==(D if q==4 else 2*D)
                assert second==pure+(comb(D,s)*2**s if D>=s else 0)
                checks+=1
    return checks

def product_cos_bound():
    # The inequality is polynomial on [-1,1]^m; this test checks its
    # behavior with opposite signs and equality at negative endpoints.
    X=[F(i,4) for i in range(-4,5)]
    checks=0
    for d in range(2,6):
        for x in product(X,repeat=d):
            assert 1-prod(x)<=sum(1-t for t in x)
            checks+=1
    return checks

if __name__=="__main__":
    print("PASS: bounded signed aliases, second-order heat comparisons, spectral collision levels, product-cos bounds:",
          signed_aliases(),expansions(),collisions(),product_cos_bound())
