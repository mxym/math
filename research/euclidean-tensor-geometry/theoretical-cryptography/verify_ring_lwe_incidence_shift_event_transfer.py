#!/usr/bin/env python3
"""Exact finite identities for a prescribed Gaussian-law comparison."""
from fractions import Fraction as F
from itertools import product
from random import Random


def squares():
    n=0
    for z,c,a,b in product(range(-7,8),range(-3,4),range(2,8),range(1,5)):
        order=F(a,b)
        if order<=1:
            continue
        assert order*z*z+(1-order)*(z-c)**2 == (z-(1-order)*c)**2-order*(order-1)*c*c
        assert -z*z+(z-c)**2 == c*c-2*c*z
        n+=1
    return n


def ratio_power(P,Q,t):
    return sum(p**t/Q[k]**(t-1) for k,p in P.items())


def weights(n,rng):
    r=[rng.randrange(1,12) for _ in range(n)]
    return tuple(F(x,sum(r)) for x in r)


def incidence():
    rng=Random(34293)
    moments=0
    edges=0
    for q,N,n,k in [(2,2,2,1),(2,3,1,2),(3,2,1,1),(4,2,1,1),(6,2,1,1)]:
        X=tuple(product(range(q),repeat=N*k))
        A=tuple(product(range(q),repeat=n*N))
        for _ in range(4):
            g=weights(len(X),rng)
            h=weights(len(X),rng)
            p={x:u for x,u in zip(X,g)}
            r={x:v for x,v in zip(X,h)}
            P={}
            Q={}
            for x in X:
                keep=[a for a in A if all(sum(a[i*N+j]*x[j*k+b] for j in range(N))%q==0
                                         for i in range(n) for b in range(k))]
                assert keep
                for a in keep:
                    P[x,a]=p[x]/len(keep)
                    Q[x,a]=r[x]/len(keep)
                assert sum(P[x,a] for a in keep)==p[x]
                assert sum(Q[x,a] for a in keep)==r[x]
                edges+=len(keep)
            for t in range(2,6):
                assert ratio_power(P,Q,t)==ratio_power(p,r,t)
                assert ratio_power(Q,P,t)==ratio_power(r,p,t)
                moments+=2
            assert sum(abs(P[z]-Q[z]) for z in P)==sum(abs(p[z]-r[z]) for z in p)
    return moments,edges


def main():
    print('PASS exact shifts / preserved integer moments / incidence pairs =',squares(),*incidence())


if __name__=='__main__':
    main()
