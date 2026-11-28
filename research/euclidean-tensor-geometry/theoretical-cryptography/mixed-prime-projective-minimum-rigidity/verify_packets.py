#!/usr/bin/env python3
"""Exact cyclotomic reductions and minimal packet arithmetic checks."""
from itertools import combinations_with_replacement,product
from math import isqrt

def prime(p):
    return p>=2 and all(p%q for q in range(2,isqrt(p)+1))

def gauss_squares():
    # Work in Z[X]/(X^p-1), then test reduction modulo Phi_p.
    cases=0
    for p in range(3,260,2):
        if not prime(p):continue
        chi=[0]+[(-1 if pow(a,(p-1)//2,p)==p-1 else 1)for a in range(1,p)]
        square=[sum(chi[a]*chi[(r-a)%p] for a in range(p))for r in range(p)]
        square[0]-=(-1)**((p-1)//2)*p
        assert len(set(square))==1
        cases+=1
    return cases

def packet_shapes():
    # Enumerate all feasible paired profiles, independently of the closed M_ell.
    tested,minimum,elementary=0,0,0
    for r in range(2,8):
        for a in combinations_with_replacement(range(1,6),r):
            e=a[::-1];L=sum(e);B=1+sum(e[3::2])
            opts=[]
            for f in product(*(range(u+1) for u in e[1::2])):
                if tuple(sorted(f,reverse=True))!=f:continue
                tested+=1
                if not any(f):continue
                ell=max(f)
                # A minimum packet must hit equality in cyclotomic cost and compression.
                w=L-sum(f)+ell-1
                assert w>=L-B
                if w==L-B:
                    opts.append((ell,f))
                    assert sum(f)==sum(min(x,ell) for x in e[1::2])
            assert opts
            if r%2==0 and set(e)=={1}:
                assert opts==[(1,(1,)*(r//2))]
                elementary+=1
            minimum+=len(opts)
    return tested,minimum,elementary

def arithmetic_extrema():
    small_complements=0
    for p in (3,5,7,11,13,17):
        for m in range(1,p-1):
            for a in range(1,6):
                d=m*p**a
                for L in range(a+1,2*a+1):
                    B=L//2;w=L-B
                    xlim=d//p**L
                    for x in range(xlim+1):
                        assert (d-x*p**L)%((p-1)*p**w)!=0
                    small_complements+=1
    # Explicit exponent-p^2 symbol pair in Q(zeta_3):
    # at q2 both q1 and zeta are cubes, and q2 is a cube at q1 and 3.
    p,q1 = 3,109
    assert prime(q1)
    # Recompute the first admissible q2 rather than presupposing a certificate.
    for k in range(1,1000):
        q=1+k*27*q1
        if prime(q) and pow(q1,(q-1)//3,q)==1:
            q2=q;break
    else:raise AssertionError
    assert q2==35317 and q2%27==1 and q2%q1==1
    return small_complements,q1,q2

def main():
    a=gauss_squares();b,c,d=packet_shapes();e,q1,q2=arithmetic_extrema()
    print(f"Gauss squares: {a}; packet profiles/minimizers/elementary panels: {b}/{c}/{d}")
    print(f"small-complement exclusions: {e}; exponent-9 symbol supports: {q1},{q2}")

if __name__=="__main__":
    main()
