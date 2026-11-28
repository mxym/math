"""Exact test of budget counts, revealed-type moment endpoints and Rényi walls."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import comb, prod


def lattice_budget():
    checked=0
    for dim in (1,2,3,4):
        for center in product((Q(-1,2),Q(0),Q(2,3)),repeat=dim):
            for R in (Q(0),Q(1,2),Q(2),Q(9,4)):
                n=sum(sum(abs(a-b) for a,b in zip(z,center))<=R
                      for z in product(range(-3,4),repeat=dim))
                assert n <= 2**dim * comb((R+dim)//1+dim,dim)
                checked+=1
    return checked


def endpoint():
    cases=observed=0
    for n in range(2,25):
        k=n//2
        T=comb(n,k)
        E=defaultdict(Q)
        for a in range(k+1):
            for b in range(n-k+1):
                r=a+b
                Z=comb(r,a)*comb(n-r,k-a)
                P=Q(comb(k,a)*comb(n-k,b),2**n)
                assert P==Q(comb(n,r)*Z,2**n*T)
                for j in (0,-1,-2,-3):
                    E[j]+=P*Q(Z)**j
                observed+=1
        assert E[0]==1 and Q(1,2**n)<=E[-3]<=E[-2]<=E[-1]
        assert E[-1]<=Q(k+1,T)
        cases+=1
    return cases,observed


def tilt():
    # rho = 1, p proportional to (1^2,2^2,3^2,5^2).
    # All escort weights and the normalized class masses are exact rationals.
    p=tuple(Q(b*b,39) for b in (1,2,3,5))
    b=(1,2,3,5)
    classes=(((0,1),(2,3)), ((0,), (1,2,3)), ((0,1,2,3),), ((0,),(1,),(2,),(3,)))
    cases=0
    for parts in classes:
        label={i:idx for idx,C in enumerate(parts) for i in C}
        B=[sum(b[i] for i in C) for C in parts]
        total=sum(z*z for z in B)
        opt=tuple(Q(b[i]*B[label[i]],total) for i in range(4))
        optC=[sum(opt[i] for i in C) for C in parts]
        assert all(p[i]*optC[label[i]]/opt[i]**2==Q(total,39) for i in range(4))
        for counts in product(range(6),repeat=4):
            n=sum(counts)
            if not n:
                continue
            q=tuple(Q(v,n) for v in counts)
            qC=[sum(q[i] for i in C) for C in parts]
            z=prod((p[i]*qC[label[i]]/q[i]**2)**v
                   for i,v in enumerate(counts) if v)
            assert z <= Q(total,39)**n
            cases+=1
    return len(classes),cases


if __name__ == "__main__":
    print("whole-output lattice budget panels:", lattice_budget())
    print("negative-endpoint binary types / row statistics:", *endpoint())
    print("order-one Rényi tilt partitions / exact type products:", *tilt())
    assert 20*Q(40,19)**19<Q(5,2)**20
    assert 5*Q(95,99)**19>Q(100,99)**20
    print("interior rate-jump rational certificates: 2")
