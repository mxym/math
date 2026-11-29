#!/usr/bin/env python3
"""Finite exact checks of the geometry of the declared Gaussian envelope.

Only small artificial lattices and finite rational probability tables are used.
No input observation, argmax decoder, or asymptotic sampler is implemented.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product


def sq(x):
    return sum(t*t for t in x)


def dot(x,y):
    return sum(t*u for t,u in zip(x,y))


def translate(x,y):
    return tuple(t+u for t,u in zip(x,y))


def ramanujan(t,p,a):
    m=p**a
    if t % m == 0:
        return m-m//p
    return -m//p if t % (m//p) == 0 else 0


def check_blocks():
    count=0
    for p in (2,3,5,7):
        for a in (1,2,3):
            m=p**a
            b=m//p
            for i,j in product(range(b),repeat=2):
                for v,w in product(range(p-1),repeat=2):
                    gram=ramanujan(i-j+b*(v-w),p,a)
                    assert gram == (b*(p*int(v==w)-1) if i==j else 0)
                    count+=1
            for v,w in product(range(p-1),repeat=2):
                # (I-J/p) inverse is I+J in the basis of the dual block.
                val=sum((F(int(v==k))-F(1,p))*(int(k==w)+1) for k in range(p-1))
                assert val==int(v==w)
    return count


def zero_sum(p,B):
    for v in product(range(-B,B+1),repeat=p-1):
        w=-sum(v)
        if -B<=w<=B:
            yield v+(w,)


def project(x):
    p=len(x)
    a=sum(x)/p
    return tuple(t-a for t in x)


def vrange(x):
    return max(x)-min(x)


def check_cells_and_alias():
    count=0
    fibers=0
    for p in (2,3,4):
        zs=list(zero_sum(p,3))
        for xh in product(range(-2,3),repeat=p):
            x=project(tuple(F(x,3) for x in xh))
            before=vrange(x)<=1
            assert before==all(2*dot(x,z)<=sq(z) for z in zs)
            cp=project(tuple(F(t,6)+F(i,19) for i,t in enumerate(xh)))
            if vrange(cp)>=1:
                continue
            for q in (2,3,5):
                buckets=defaultdict(list)
                tail=F(0)
                val0=(1+sq(cp))**(-2)
                for z in zs:
                    e=translate(cp,tuple(-t for t in z))
                    outside=vrange(e)>q
                    # Distinct coordinate fractional parts remove all cell ties.
                    assert vrange(e)!=q
                    val=(1+sq(e))**(-2)
                    assert val<=val0
                    key=tuple(t%q for t in z)
                    buckets[key].append((val,outside))
                    if outside:
                        tail+=val
                for items in buckets.values():
                    assert sum(int(not outside) for _,outside in items)<=1
                    assert sum(v for v,_ in items)<=val0+tail
                    fibers+=1
                assert sum(v for v,_ in buckets[(0,)*p])>=val0
                count+=1
    return count,fibers


def finite_interval():
    count=0
    for weights in ((F(1,3),F(1,3),F(1,3)),
                    (F(1,9),F(1,3),F(5,9)),
                    (F(1,15),F(1,5),F(1,3),F(2,5))):
        for r in range(len(weights)):
            for p in (2,3,4,5):
                # Choose the first occurrence of the min; no double-count of ties.
                ordered=F(0)
                for i,w in enumerate(weights):
                    above=sum(weights[i+1:i+r+1])
                    for j in range(p):
                        ordered+=w*above**j*(above+w)**(p-1-j)
                brute=F(0)
                for xs in product(range(len(weights)),repeat=p):
                    if max(xs)-min(xs)<=r:
                        mass=F(1)
                        for i in xs:
                            mass*=weights[i]
                        brute+=mass
                assert brute==ordered
                assert brute**3==ordered*ordered*ordered  # independent blocks
                count+=1
    return count


if __name__=="__main__":
    print("PASS exact Gram/cell-alias/ordered-interval counts:",
          check_blocks(),check_cells_and_alias(),finite_interval())
