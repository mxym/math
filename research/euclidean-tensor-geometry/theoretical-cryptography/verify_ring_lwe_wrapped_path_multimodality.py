#!/usr/bin/env python3
"""Synthetic exact winding minima, CRT collisions and cyclic isolation."""
from itertools import product
from math import prod
from fractions import Fraction as F

def moddist(a,q):
    x=a%q
    return min(x,q-x)

def square_checks():
    n=0
    for q,ps in [(6,(3,)),(30,(3,5)),(210,(3,5,7)),(2310,(3,5,7,11))]:
        for p in ps:
            k=q//(2*p)
            vals=[]
            for j in range(q):
                d=F(moddist(j,q),q)
                u=(p-1)*d*d+(F(1,2)-d)**2
                assert u==p*(d-F(1,2*p))**2+F(p-1,4*p)
                if j in (k,q-k):assert u==F(p-1,4*p)
                else:assert u-F(p-1,4*p)>=F(p,q*q)
                vals.append(u)
                n+=1
            assert {j for j,u in enumerate(vals) if u==min(vals)}=={k,q-k}
    return n

def sites():
    primes=(3,5,7,11,13,17,19,23,29,31,37,41)
    hit=0
    for t in range(1,len(primes)+1):
        ps=primes[:t]
        P=prod(ps);q=2*P
        ks=[P//p for p in ps]
        S={sum(a*b for a,b in zip(e,ks))%q for e in product((-1,1),repeat=t)}
        assert len(S)==2**t and all(j%2==t%2 for j in S)
        assert not any((j+1)%q in S for j in S)
        assert all(all(k%p==0 for j,k in enumerate(ks) if i!=j) and ks[i]%p!=0
                   for i,p in enumerate(ps))
        hit+=len(S)
    return hit

if __name__=="__main__":
    print("PASS exact edge energies / isolated signed sums =",square_checks(),sites())
