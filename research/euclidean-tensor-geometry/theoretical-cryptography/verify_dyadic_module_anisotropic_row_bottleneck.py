#!/usr/bin/env python3
"""Finite checks of row-subset bounds, grid covering and prime-power weights."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random

import mpmath as mp

rng=Random(2839601)


def subsets(l):
    return [c for r in range(1,l+1) for c in combinations(range(l),r)]


def row_exponents():
    count=0
    for _ in range(430):
        l=rng.randrange(2,9); k=rng.randrange(1,l)
        ex=rng.sample(range(-150,151),l)
        ex=[F(i,rng.randrange(1,16)) for i in ex]
        S=subsets(l)
        m=min((sum(ex[i] for i in J)+min(len(J),k))/len(J) for J in S)
        seq=sorted(ex)
        assert m==min((sum(seq[:j])+min(j,k))/j for j in range(1,l+1))
        X=[m-i for i in ex]
        assert all(sum(X[i] for i in J)<=min(k,len(J)) for J in S)
        assert any(sum(X[i] for i in J)==min(k,len(J)) for J in S)
        delta=F(1,rng.randint(2,97))
        T=[max(F(0),x) for x in X]
        Y=[delta*(x//delta) for x in T]
        assert all(0<=y<=x<=y+delta and x<=1 for y,x in zip(Y,T))
        assert all(sum(Y[i] for i in J)<=min(k,len(J)) for J in S)
        assert min((min(k,len(J))-sum(Y[i] for i in J))/len(J) for J in S)>=0
        count+=len(S)
    return count


def bn(l,k,p,a,b,c):
    return sum(mp.binomial(l,r)*c**r *
               (mp.power(p,-(k-r)*b) if r<k else
                mp.power(p,-(r-k)*(a-b)))
               for r in range(l+1))


def costs():
    count=0
    for _ in range(180):
        l=rng.randrange(2,9); k=rng.randrange(1,l)
        p=rng.choice((2,3,5,7,17))
        a=rng.choice((1,2,5,13,38));h=rng.choice((1,3,9,21))
        q=p**a
        c=mp.power(a+1,-1/mp.mpf(k*h))/(64*l)
        W=[mp.power(q,mp.mpf(rng.randrange(-25,25))/rng.randint(1,15))
           for _ in range(l)]
        W.sort()
        s=min(mp.fprod(W[:j])**(1/mp.mpf(j))*mp.power(q,mp.mpf(min(k,j))/j)
              for j in range(1,l+1))
        vals=[]
        for b in range(a+1):
            d=p**b
            upper=bn(l,k,p,a,b,c)
            direct=mp.power(p,-k*b)*mp.fprod(1+c*s/w*d/q for w in W)
            assert direct<=upper+mp.mpf("1e-43")
            vals.append(upper)
            count+=1
        root=mp.fsum(x**h for x in vals)**(1/mp.mpf(h))
        U=mp.power(1-mp.power(p,-h),-1/mp.mpf(h))
        assert root<=U*((1+c)**l+mp.binomial(l,k)*c**k*(a+1)**(1/mp.mpf(h))) \
                     +mp.mpf("1e-43")
        assert root<=U*mp.exp(mp.mpf(1)/8)
    return count


def coordinate_index():
    count=0
    for q,l,k in [(3,3,1),(4,3,2),(5,4,2),(9,3,2),(25,3,1)]:
        S=subsets(l)
        A=[[rng.randrange(q) for i in range(l)] for j in range(k)]
        for J in S:
            im={tuple(sum(A[j][i]*v for i,v in zip(J,vs))%q for j in range(k))
                for vs in product(range(q),repeat=len(J))}
            assert len(im)<=q**min(k,len(J))
            assert q**k%len(im)==0
            count+=1
    return count


if __name__=="__main__":
    mp.mp.dps=50
    print("PASS row subsets / weighted costs / coordinate indices =",
          row_exponents(), costs(), coordinate_index())
