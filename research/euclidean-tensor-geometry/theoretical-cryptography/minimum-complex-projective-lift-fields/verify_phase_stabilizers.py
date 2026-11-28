#!/usr/bin/env python3
"""Exact phase-field enumeration by stabilizers in finite splitting fields."""
from itertools import product
from math import gcd, prod
from collections import Counter


def sqrt_sign(q,u):
    if q==2:
        return int(u%8 in (3,5))
    if q==3:
        return int(u%12 in (5,7))
    if q==5:
        return int(u%5 in (2,3))
    raise ValueError(q)


def example(data,N):
    U=tuple(u for u in range(1,N) if gcd(N,u)==1)
    ns=[n for q,n in data]
    assert all(N%n==0 for n in ns)
    assert all(N%{2:8,3:12,5:5}[q]==0 for q,n in data if n%2==0)
    ms=[n//gcd(2,n) for n in ns]
    lower=prod(ns)
    R=prod(ms)
    C=lower//R
    # In the splitting field an automorphism has cyclotomic unit u and
    # sends alpha_j to alpha_j*zeta_(n_j)^k. For every even n_j its
    # parity must match the sign of alpha_j^(n_j/2)=sqrt(q_j).
    valid=[tuple(sqrt_sign(q,u) if n%2==0 else 0 for u in U) for q,n in data]
    table=[]
    # Store directly the unique possible k fixing the generator, plus
    # an independent check of whether the corresponding core power is fixed.
    for j,n in enumerate(ns):
        step=N//n
        F=[]
        for a in range(N):
            row=[]
            for z,u in enumerate(U):
                b=(u-1)*a
                k=None
                if b%step==0:
                    k=(-b//step)%n
                    if n%2==0 and k%2!=valid[j][z]:
                        k=None
                iscore=(ms[j]*(b+valid[j][z]*step))%N==0
                row.append((k,iscore))
            F.append(row)
        table.append(F)
    mins={}
    evaluated=0
    for indices in product(range(N),repeat=len(data)):
        stab=[]
        core=[]
        for z,u in enumerate(U):
            row=[X[a][z] for X,a in zip(table,indices)]
            if all(b for k,b in row):
                core.append(u)
            if all(k is not None for k,b in row):
                stab.append((u,tuple(k for k,b in row)))
        assert len(stab)==len(core) and len(stab)>0
        assert len(U)%len(core)==0
        degree=R*(len(U)//len(core))
        assert degree%lower==0
        if degree==lower:
            mins[tuple(stab)]=tuple(core)
        evaluated+=1
    bycore=Counter(mins.values())
    assert set(bycore.values())=={R}
    marked=any(q==2 and n%2==0 for q,n in data)
    assert len(bycore)==C+(C//2 if marked else 0)
    assert len(mins)==lower+(lower//2 if marked else 0)
    return (N,evaluated,lower,len(bycore),len(mins))


samples=[
    (((2,2),),24),
    (((3,2),),24),
    (((2,4),),48),
    (((2,8),),96),
    (((2,3),),24),
    (((2,6),),72),
    (((3,4),(5,2)),120),
    (((2,4),(3,3)),144),
    (((2,2),(3,2)),24),
]
print("conductor / phase tuples / minimum degree / cores / fields:",[example(*a) for a in samples])
