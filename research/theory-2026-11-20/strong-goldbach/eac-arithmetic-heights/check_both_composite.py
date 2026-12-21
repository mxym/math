#!/usr/bin/env python3
"""Exact tests of finite identities in BothComposite.md, not asymptotic estimates."""
from fractions import Fraction as Q
from itertools import combinations
from math import gcd, lcm, prod

from finite import require


def subsets(s):
    return (a for j in range(len(s)+1) for a in combinations(s, j))


def factors(x):
    ps = []
    for p in range(2,x+1):
        if p*p>x:
            break
        if x%p==0:
            ps.append(p)
            while x%p==0:
                x //= p
    return tuple(ps + ([x] if x>1 else []))


def selberg():
    count = 0
    for N in (60, 98, 110, 182):
        for omitted in ((),(2,5),(3,7,11)):
            ps = tuple(p for p in (2,3,5,7,11,13) if p not in omitted)
            a = {prod(t):prod((Q(1 if N%p==0 else 2,p) for p in t),start=Q(1))
                 for t in subsets(ps)}
            b = {prod(t):prod((a[p]/(1-a[p]) for p in t),start=Q(1))
                 for t in subsets(ps)}
            mu = {prod(t):(-1)**len(t) for t in subsets(ps)}
            for w in (1,5,15,31,80):
                support = [j for j in a if j<=w]
                H = sum(b[j] for j in support)
                lam = {j:sum(mu[s//j]*mu[s]*b[s] for s in support if s%j==0)
                       /H/a[j] for j in support}
                require(lam[1]==1 and max(map(abs,lam.values()))==1, ("weights",N,w))
                total = sum(lam[i]*lam[j]*a[lcm(i,j)] for i in support for j in support)
                require(total==1/H, ("Selberg",N,w,total,H))
                count += 1
    print("exact Selberg forms PASS", count)


def phi(n):
    for p in factors(n):
        n = n//p*(p-1)
    return n


def local_split():
    # Start with arbitrary small multiplicative masks, including prime squares.
    mu = {d:(-1)**len(factors(d)) if prod(factors(d))==d else 0 for d in range(1,151)}
    count=0
    for D in (1, 2, 6, 9, 15, 49, 75, 140):
        for s in range(1,40):
            if gcd(D,s)!=1:
                continue
            for den in (int,phi):
                left = sum(Q(mu[q]*(q%13-6),den(lcm(q,D))) for q in mu if gcd(q,s)==1)
                right = sum(Q((-1)**len(U)*mu[v]*((prod(U)*v)%13-6),den(D)*den(v))
                            for U in subsets(factors(D)) for v in mu
                            if prod(U)*v<=150 and gcd(v,s*D)==1)
                require(left==right, ("split",D,s,den,left,right))
                count += 1
    print("lcm and harmonic splittings PASS", count)


def mask(A,B):
    # An asymmetric, nonseparable sign depending on both sets.
    return 1 if (prod(A)*prod(B)+sum(A)+3*sum(B))%11<5 else -1


def coef(A,B):
    return sum((-1)**(len(A)+len(B)-len(a)-len(b))*mask(a,b)
               for a in subsets(A) for b in subsets(B))


def finite_moments():
    # Integer values on divisor samples. Here one may test finite identities
    # with discontinuous cutoffs, without approximating a smooth kernel.
    last = 1500
    supp = [factors(i) for i in range(last+1)]
    tags = [tuple(p for p in s if p<=13) for s in supp]
    prime = [int(s==(j,)) for j,s in enumerate(supp)]
    sf = [prod(s)==j for j,s in enumerate(supp)]
    scores = [[sum((-1)**len(a) for a in subsets(s) if prod(a)<=D)
               for s in supp] for D in (11,17)]
    c = {(A,B):coef(A,B) for A in set(tags) for B in set(tags)}
    pairs=truncated=0
    for N in range(60,last+1,2):
        G=CC=SS=VS=SV=0
        for n in range((N+2)//3,2*N//3+1):
            r=N-n
            if gcd(n,r)>1 or not sf[n] or not sf[r]:
                continue
            A,B=tags[n],tags[r]
            w = mask(A,B)
            val = sum(c[a,b] for a in subsets(A) for b in subsets(B))
            require(val==w,("mask inversion",n,r))
            short = sum(c[a,b] for a in subsets(A) for b in subsets(B)
                        if len(a)<=1 and len(b)<=1)
            if short!=w:
                require(max(len(A),len(B))>1,("tail",n,r))
                truncated += 1
            x,y=scores[0][n],scores[1][r]
            u,v=prime[n],prime[r]
            G += u*v
            SS += w*x*y
            VS += w*u*y
            SV += w*x*v
            if not (u or v):
                CC += w*x*y
            pairs+=1
        require(CC==SS-VS-SV+G*mask((),()),("polarization",N))
    require(truncated>0,"test must exercise a nonempty discarded set")
    print("mask inversion and exact signed identity PASS",pairs,truncated)


if __name__=="__main__":
    selberg()
    local_split()
    finite_moments()
