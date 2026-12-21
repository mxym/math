#!/usr/bin/env python3
"""Exact orthogonality and Jacobi matrix checks without floating point phases."""
from collections import Counter
from itertools import product
from math import gcd
from check_both_composite import factors
from finite import require


def roots(q):
    # Sum of coefficients times q-th roots of unity, modulo the cyclotomic polynomial.
    a = [1]+[0]*(q-1)+[-1]
    for k in range(1,q):
        if q%k==0:
            a = exact_division(a, list(roots(k)))
    return tuple(a)


def exact_division(a,b):
    a = a.copy()
    q = [0]*(len(a)-len(b)+1)
    for i in reversed(range(len(q))):
        c = a[i+len(b)-1]//b[-1]
        q[i] = c
        if c:
            for j,v in enumerate(b):
                a[i+j] -= c*v
    require(not any(a), ("polynomial",a,b))
    return q


def tables():
    tests = transforms = 0
    for q,g,N in ((29,2,14),(31,3,14),(41,6,20),(47,5,22),(59,2,28)):
        d = q-1
        # The listed generators are used only for these tiny finite tables.
        units = [pow(g,j,q) for j in range(d)]
        require(sorted(units)==list(range(1,q)), ("unit table",q))
        poly = roots(d)
        matrix = {}
        for t in (1,N):
            # Each row is indexed by an exponent for the formal sum of roots.
            pairs = [(i,j) for i,x in enumerate(units) for j,y in enumerate(units)
                     if (x+y)%q==t]
            require(len(pairs)==q-2, ("pairs",t,q))
            for u in range(d):
                for v in range(d):
                    terms = Counter((u*i-v*j)%d for i,j in pairs)
                    if t==1:
                        matrix[u,v] = terms
                        # Norm squared of the unnormalized Jacobi sum.
                        if u!=v:
                            sq = [0]*d
                            for i,c in terms.items():
                                for j,h in terms.items():
                                    sq[(i-j)%d] += c*h
                            sq[0] -= q if u and v else 1
                            exact_division(sq,poly)
                            tests += 1
                    else:
                        offset = next(i for i,x in enumerate(units) if x==t)
                        expected = Counter({(j+(u-v)*offset)%d:c
                                            for j,c in matrix[u,v].items()})
                        require(terms==expected, ("phase",q,t,u,v))
        def prime(n):
            return n>=2 and factors(n)==(n,)
        primes = [p for p in range((N+2)//3,2*N//3+1) if prime(p)]
        sums = [t for t in range((2*N+2)//3,4*N//3+1)]
        require(not (set(primes)&set(sums)), ("principal",q))
        for t in sums:
            pairs = [(i,j) for i,x in enumerate(units) for j,y in enumerate(units)
                     if (x+y)%q==t]
            # Applying chi orthogonality on the right and on the left.
            right = Counter(units[i] for i,j in pairs if units[j] in primes)
            direct = Counter((t-p)%q for p in primes)
            require(right==direct and sum(right.values())==len(primes), ("image",t))
            require(sum(right[p] for p in primes)==sum(p+r==t for p in primes for r in primes),
                    ("form",t))
            transforms += 1
        require(sum(p+r in sums for p,r in product(primes,repeat=2))==len(primes)**2, N)
    print("Jacobi norms and projection identities PASS",tests,transforms)


def energy():
    targets = offdiag = 0
    for N in range(60,1251,2):
        P = [p for p in range((N+2)//3,2*N//3+1) if factors(p)==(p,)]
        Y = [N-p for p in P]
        def moment(E):
            return sum(v*v for v in Counter(a*b for a,b in product(E,repeat=2)).values())
        base = 2*len(P)**2-len(P)
        require(moment(P)==base, N)
        ratios = Counter((u//gcd(u,x),x//gcd(u,x)) for u,x in product(Y,repeat=2))
        extra = sum(v*(v-1) for (a,b),v in ratios.items() if a!=b)
        require(moment(Y)==base+extra, ("energy",N))
        offdiag += extra
        targets += 1
    print("reflection energies PASS",targets,"nontrivial solutions",offdiag)


if __name__=="__main__":
    energy()
    tables()
