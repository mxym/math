#!/usr/bin/env python3
"""Standard-library exact finite checks, not a proof of the stability bound."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd,prod
from random import Random

def cyclic_difference_sets():
    cases=0
    for q in range(1,13):
        for mask in range(1,1<<q):
            A=[x for x in range(q) if mask>>x&1]
            D={(x-y)%q for x in A for y in A}
            if 2*len(D)<3*len(A):
                assert all((x+y)%q in D for x,y in product(D,repeat=2))
                assert q%len(D)==0
                cases+=1
    return cases

def pigeonhole_subgroup():
    cases=0
    for d in range(1,5):
        for qv in product(range(1,9),repeat=d):
            q=prod(qv)
            for s in range(1,q+1):
                if q%s:
                    continue
                rem=s
                alloc=[]
                for u in qv:
                    v=gcd(u,rem)
                    alloc.append(v);rem//=v
                assert rem==1 and prod(alloc)==s and all(u%v==0 for u,v in zip(qv,alloc))
                cases+=1
    return cases

def clip_product(q,m,p,b):
    value=F(0)
    for x in product(range(q),repeat=m-1):
        Y=prod(f[y] for f,y in zip(p,(*x,-sum(x)%q)))
        value+=min(b,Y)
    return value

def clipping():
    r=Random(2806)
    cases=0
    for q in range(2,8):
        for m in (3,4):
            for _ in range(32):
                A=[tuple(r.randrange(7) for x in range(q)) for i in range(m)]
                if any(not sum(z) for z in A):
                    continue
                p=[tuple(F(x,sum(z)) for x in z) for z in A]
                for h in range(1,q+2):
                    y=clip_product(q,m,p,F(1,h**m))
                    assert y<=F(1,h)
                    if y==F(1,h):
                        supports=[{x for x in range(q) if f[x]} for f in p]
                        H={ (x-y)%q for x,y in product(supports[0],repeat=2)}
                        assert len(H)==h
                        assert all(f==0 or f==F(1,h) for a in p for f in a)
                        assert all(len(A)==h and { (x-y)%q for x,y in product(A,repeat=2)}==H
                                   for A in supports)
                    cases+=1
    return cases

def exact_coset_examples():
    cases=0
    for q in range(1,15):
        for m in (3,4):
            a=F(1,q**(m-1))
            for s in range(1,q+1):
                if q%s:
                    continue
                t=q//s
                if (q**(m-1))%(s**m):
                    continue
                k=q**(m-1)//s**m
                keys=list(product(range(t),repeat=m-1))[:k]
                assert len(keys)==k
                points=set()
                for key in keys:
                    last=-sum(key)%t
                    C=[tuple(u+t*j for j in range(s)) for u in (*key,last)]
                    inside=set(tuple((*x,-sum(x)%q)) for x in product(*C[:-1]))
                    assert all(x[-1] in C[-1] for x in inside)
                    assert len(inside)==s**(m-1) and not inside&points
                    points|=inside
                assert a==F(1,k*s**m)
                assert len(points)*a==F(1,s)
                cases+=1
    return cases

def nearest(u):
    return (2*u.numerator+u.denominator)//(2*u.denominator)

def quadratic_examples():
    cases=0
    for m in range(3,8):
        for n in range(12,187):
            q=2*n*(n+1)
            a=F(1,q**(m-1))
            K=nearest(1/(a*(n+F(1,2))**m))
            hpow=1/(a*K)
            assert (n+F(3,8))**m <= hpow <= (n+F(5,8))**m
            v0,v1=a*n**m,a*(n+1)**m
            k=nearest((1-K*v0)/(v1-v0))
            assert 0<=k<=K
            w=(K-k)*v0+k*v1
            assert abs(w-1)<= (v1-v0)/2
            assert K<= ((q//n)**(m-1))//2
            assert K<= ((q//(n+1))**(m-1))//2
            S=a*((K-k)*n**(m-1)+k*(n+1)**(m-1))*min(1,1/w)
            f=100*m**2
            assert hpow*S**m<=1
            if n**2>f:
                assert hpow*S**m>=(1-F(f,n**2))**m
            cases+=1
    return cases

if __name__=="__main__":
    print("PASS: difference sets, divisor allocations, clipped products, exact coset fixtures, quadratic mixtures:",
          cyclic_difference_sets(),pigeonhole_subgroup(),clipping(),exact_coset_examples(),quadratic_examples())
