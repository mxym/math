#!/usr/bin/env python3
"""Finite synthetic sector coefficients and separation checks."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

rng=Random(7502841)


def crt_fixture(P,g,k,l):
    R=list(product(range(P),repeat=g))
    # A tiny product-algebra model with arbitrary supplied forward tables.
    v=[[[rng.randrange(1,15) for _ in range(P)] for j in range(g)]
       for i in range(l)]
    r=[]
    for T in range(1<<g):
        cnt=(P**k-1)**T.bit_count()
        w=F(cnt,P**(g*k))
        for i in range(l):
            for j in range(g):
                w*=F(sum(v[i][j]),P) if (T>>j)&1 else v[i][j][0]
        r.append(w)
    rhs=sum(r)
    rho=F(P**k-1,P**l)
    zero=F(1,P**(g*k))*(1+rho)**g
    obs=0
    count=0
    for A in product(R,repeat=k*l):
        for S in product(R,repeat=k):
            z=1
            allzero=True
            for i in range(l):
                for j in range(g):
                    x=sum(A[k*i+h][j]*S[h][j] for h in range(k))%P
                    z*=v[i][j][x]
                    allzero=allzero and x==0
            if allzero: count+=1
            obs+=z
    assert F(obs,P**(g*(k+k*l)))==rhs
    assert F(count,P**(g*(k+k*l)))==zero
    for J in range(1,1<<g):
        coeff=sum(rho**T.bit_count() for T in range(1<<g) if (T&J)==J)
        assert coeff==rho**J.bit_count()*(1+rho)**(g-J.bit_count())
    return P**(g*(k+k*l)),(1<<g)-1


def separation(q,n,w):
    assert pow(w,n,q)==q-1
    modes=[pow(w,j,q) for j in range(1,2*n,2)]
    qinv=pow(n,-1,q)
    E=[[qinv*pow(pow(z,-1,q),j,q)%q for j in range(n)] for z in modes]
    # Independent CRT interpolation and stable determinant shortest bound.
    for i in range(n):
        for j,z in enumerate(modes):
            assert sum(E[i][h]*pow(z,h,q) for h in range(n))%q==int(i==j)
    count=0
    for d in (1,2):
        for S in combinations(range(n),d):
            for c in product(range(q),repeat=d):
                if not any(c): continue
                v=[sum(a*E[i][h] for a,i in zip(c,S))%q for h in range(n)]
                norm=sum(min(x,q-x)**2 for x in v)
                assert norm**n>=q**(2*(n-d))
                count+=1
    return count


if __name__=="__main__":
    m=[crt_fixture(*v) for v in [(2,2,1,2),(3,2,1,2),(3,1,2,3),(5,1,1,3),(2,2,2,3)]]
    print("PASS average terms / coefficients =",*(sum(a) for a in zip(*m)),
          "; separation checks =",separation(17,4,2)+separation(17,8,3))
