#!/usr/bin/env python3
"""Exact Fourier coarsening checks in Q[z]/(z^(q/2)+1), for q powers of two."""
from fractions import Fraction as F
from itertools import product
from random import Random


def add_to(row,exp,scalar,q):
    i=exp%q
    if i < q//2:
        row[i]+=scalar
    else:
        row[i-q//2]-=scalar


def summation(rows):
    return tuple(sum(x) for x in zip(*rows))


def overlap(u,v):
    return sum(F(a)*b for a,b in zip(u,v))


def laws(q,h,a,w):
    step=q//h
    norm=sum(x*x for x in a)
    exact=[]
    for k in range(q):
        acc=[F(0)]*(q//2)
        for i,j in product(range(q),repeat=2):
            coeff=F(a[i]*a[j],q*norm)*overlap(w[i],w[j])
            add_to(acc,k*(i-j),coeff,q)
        exact.append(tuple(acc))
    folded=tuple(summation(exact[k::h]) for k in range(h))
    coarse=[]
    for k in range(h):
        acc=[F(0)]*(q//2)
        for i,j in product(range(q),repeat=2):
            if (i-j)%step==0:
                coeff=F(a[i]*a[j],h*norm)*overlap(w[i],w[j])
                add_to(acc,k*(i-j),coeff,q)
        coarse.append(tuple(acc))
    assert folded==tuple(coarse)
    assert summation(folded)==(1,)+(0,)*(q//2-1)
    return tuple(exact),folded


def model(q,h,a,w,ideal):
    before,folded=laws(q,h,a,w)
    _,target=ideal
    step=q//h
    norm=sum(x*x for x in a)
    J=F(0)
    E=F(0)
    B=F(0)
    constant=True
    for c in range(step):
        ids=[i for i in range(c,q,step) if a[i]>0]
        if not ids:
            continue
        constant=constant and all(w[i]==w[ids[0]] for i in ids)
        S=sum(a[i]*a[i] for i in ids)
        B=max(B,h*F(max(a[i]*a[i] for i in ids),S))
        for i,j in product(ids,repeat=2):
            d=1-overlap(w[i],w[j])
            assert d>=0
            J+=F(a[i]*a[j],h*norm)*d
            E+=F(a[i]*a[i]*a[j]*a[j],S*norm)*d
    assert target[0][0]-folded[0][0]==J
    assert not any(target[0][1:]) and not any(folded[0][1:])
    assert (J==0)==(target==folded)==constant
    assert 0<=E<=B*J and 0<=E<=1


if __name__=="__main__":
    rng=Random(20261130)
    W=((F(1),F(0)),(F(0),F(1)),(F(3,5),F(4,5)),(F(-1),F(0)))
    ntests=0
    conv=0
    for q in (4,8,16):
        for h in range(1,q+1):
            if q%h:
                continue
            for _ in range(12):
                a=tuple(rng.randrange(0,6) for i in range(q))
                if not any(a):
                    a=(1,)+(0,)*(q-1)
                ideal=laws(q,h,a,(W[0],)*q)
                step=q//h
                varying=tuple(rng.choice(W) for i in range(q))
                const=tuple(W[i%step%len(W)] for i in range(q))
                for w in (varying,const):
                    model(q,h,a,w,ideal)
                    ntests+=1
                coset_tag=tuple(tuple(int(j==i%step) for j in range(step))
                                for i in range(q))
                bytag,tagcoarse=laws(q,h,a,coset_tag)
                assert tagcoarse==ideal[1]
                infull=ideal[0]
                for k in range(q):
                    assert bytag[k]==tuple(x/step for x in summation(infull[k%h::h]))
                    conv+=1
    assert (ntests,conv)==(288,1488),(ntests,conv)
    print("PASS coarse Fourier coherence: rational cyclotomic laws, exact tag averaging",
          (ntests,conv))
