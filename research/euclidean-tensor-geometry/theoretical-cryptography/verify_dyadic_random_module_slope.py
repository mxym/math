#!/usr/bin/env python3
"""Tiny checks of ideal prefix sizes and cost bounds for the forward slope note."""
from collections import defaultdict
from itertools import product
from random import Random

import mpmath as mp

rng=Random(853648)


def ideals(p,a,n):
    q=p**a
    R=list(product(range(q),repeat=n))
    def mul(x,y):
        return tuple(sum(x[i]*y[(j-i)%n]*(1 if i<=j else -1)
                         for i in range(n))%q for j in range(n))
    I={v:frozenset(mul(v,u) for u in R) for v in R}
    return q,R,mul,I


def one_case(p,a,n):
    q,R,mul,I=ideals(p,a,n)
    Z=lambda b,s:sum(mp.exp(-mp.pi*(b*i/s)**2) for i in range(-31,32))
    family=set(I.values())
    N=0
    nr=0
    # Independent count by the p-divisible coefficients of actual ideal elements.
    for J in family:
        d=[]
        for b in range(a):
            k=p**b
            r=len({tuple((x//k)%p for x in v) for v in J if all(c%k==0 for c in v)})
            db=0
            while r>1:
                assert r%p==0
                r//=p;db+=1
            d.append(db)
        assert d==sorted(d)
        D=[]
        old=1
        for j in range(1,n+1):
            r=len({v[:j] for v in J})
            assert r==p**sum(min(j,b) for b in d)
            D.append(r//old);old=r
            N+=1
        assert old==len(J)
        for s in map(mp.mpf,(".63","1.42","3.8")):
            W=[sum(mp.exp(-mp.pi*((r+q*i)/s)**2) for i in range(-31,32))
               for r in range(q)]
            mass=sum(mp.fprod(W[r] for r in v) for v in J)
            top=mp.fprod(Z(q/dj,s) for dj in D)
            assert mass<top+mp.mpf("1e-38")
            nr+=1
        if p==2:
            b=len(J).bit_length()-1
            assert len(J)==2**b
            z,r=divmod(b,n)
            assert D==[2**(z+1)]*r+[2**z]*(n-r)
    if p==2:
        assert len(family)==a*n+1
    return len(family),N,nr


def collision():
    num=0
    for p,a,n in [(3,1,2),(2,2,2),(2,1,2)]:
        q,R,mul,I=ideals(p,a,n)
        for _ in range(25):
            v,w=rng.choices(R,k=2)
            J={tuple((r+s)%q for r,s in zip(x,y)) for x in I[v] for y in I[w]}
            H=defaultdict(int)
            for a,b in product(R,repeat=2):
                x,y=mul(a,v),mul(b,w)
                H[tuple((r+s)%q for r,s in zip(x,y))]+=1
            assert set(H)==J and set(H.values())=={len(R)**2//len(J)}
            num+=1
    return num


def norm_cases():
    num=0
    for p in (2,3,5,11):
        for a,n,l in product((1,3,9),(1,2,4,8),(2,3,5,9)):
            for k in range(1,l):
                c=1/mp.mpf(8*l)
                F=lambda b:(mp.power(p,-mp.mpf(k*b)/l)+
                             c*mp.power(p,-(1-mp.mpf(k)/l)*(a-b)))**l
                if p==2:
                    with_layer=sum(F(z)**(n-r)*F(z+1)**r
                                   for z in range(a) for r in range(n))+F(a)**n
                    bound=2*n*(1+c)**(l*n)/(1-2.0**(-n))
                    assert with_layer<=bound
                else:
                    f=1
                    while pow(p,f,2*n)!=1:
                        f+=1
                    P=p**f
                    lhs=sum(F(b)**f for b in range(a+1))**(n//f)
                    rhs=(1+c)**(l*n)*(1-mp.mpf(1)/P)**(-n//f)
                    assert lhs<=rhs+mp.mpf("1e-35")
                num+=1
    return num


if __name__=="__main__":
    mp.mp.dps=48
    data=[one_case(*z) for z in [(2,2,2),(2,2,4),(2,3,2),(3,2,2),
                                 (3,1,4),(5,1,2),(5,2,2),(5,1,4)]]
    print("PASS ideals / prefix sizes / theta bounds =",*(sum(x) for x in zip(*data)),
          "; collision maps =",collision(),"; norm bounds =",norm_cases())
