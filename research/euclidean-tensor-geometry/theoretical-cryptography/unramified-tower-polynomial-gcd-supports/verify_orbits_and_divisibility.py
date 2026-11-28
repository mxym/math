#!/usr/bin/env python3
"""Check residue-orbit equations and finite divisibility panel signatures."""
from math import gcd, isqrt
from itertools import product
from random import Random

# Binary polynomial representations of the residue fields.
polys={1:0b10,2:0b111,3:0b1011,4:0b10011,5:0b100101}
def reduce(a,b):
    while a.bit_length()>=b.bit_length():
        a^=b<<(a.bit_length()-b.bit_length())
    return a

for f,b in polys.items():
    for d in range(1,f//2+1):
        assert all(reduce(b,c) for c in range(1<<d,1<<(d+1)))

def mult(a,b,f):
    w=0
    while b:
        if b&1: w^=a
        a<<=1
        b>>=1
    return reduce(w,polys[f])

def square(x,f): return mult(x,x,f)

orbits=[]
todo=set(product(range(4),repeat=2))
while todo:
    t=min(todo)
    u=tuple(square(x,2) for x in t)
    todo-={t,u}
    if t==u:
        orbits.append((1,t,None,None))
    else:
        j=next(i for i in (0,1) if t[i]>1)
        alpha=t[j]
        assert square(alpha,2)^alpha^1==0
        coords=[next((a,b) for a,b in product((0,1),repeat=2)
                     if a^mult(b,alpha,2)==t[k]) for k in (0,1)]
        orbits.append((2,t,j,coords))
assert (sum(d==1 for d,*_ in orbits),sum(d==2 for d,*_ in orbits))==(4,6)

def gate(orbit,x,y,f):
    d,t,j,c=orbit
    if d==1:return (x,y)==t
    beta=(x,y)[j]
    return (square(beta,f)^beta^1)==0 and (x,y)==tuple(
        a^mult(b,beta,f) for a,b in c)

checks=0; panels=[]; scalar=[]
for f in range(1,6):
    n=1<<f;size_small=0;available=set()
    for x,y in product(range(n),repeat=2):
        hits=[i for i,o in enumerate(orbits) if gate(o,x,y,f)]
        checks+=len(orbits)
        assert len(hits)<=1
        expected_small=(x<2 and y<2) or (f%2==0 and all(
            square(square(t,f),f)==t for t in (x,y)))
        bulk=mult(square(x,f)^x,square(square(x,f),f)^x,f)!=0
        assert bool(hits)==expected_small and not (hits and bulk)
        if f<=2:assert hits and not bulk
        if hits:size_small+=1;available.update(hits)
    assert available=={i for i,(d,*_) in enumerate(orbits) if f%d==0}
    assert any(square(square(x,f),f)!=x and square(x,f)!=x
               for x in range(n))==(f>2)
    panels.append(size_small)
    scalar.append(sorted({2 if square(x,f)==x else 1 for x in range(n)}))
assert scalar==[[2],[1,2],[1,2],[1,2],[1,2]]
print("small-orbit equation checks / partition sizes:",checks,panels)
print("scalar content-obstruction support sizes:",[len(s) for s in scalar])

def label(f,h,m):return (0,f) if f<=h else (1,gcd(f,m))
def divisors(g):
    z=set()
    for i in range(1,isqrt(g)+1):
        if g%i==0:z.update((i,g//i))
    return z

rng=Random(341817)
case_no=0;total=0
for h,m in [(0,1),(0,12),(7,1),(7,12)]+[
          (rng.randrange(19),rng.randrange(1,51)) for _ in range(160)]:
    target=set()
    for f in range(1,h+1):
        for g in range(f,h+1,f):target.add(((0,f),(0,g)))
    ds=divisors(m)
    for d,e in product(ds,repeat=2):
        if e%d==0:target.add(((1,d),(1,e)))
    for f,e in product(range(1,h+1),ds):
        if e%gcd(f,m)==0:target.add(((0,f),(1,e)))
    seen=set()
    for g in range(1,(h+m)*m+h+2):
        for d in divisors(g):
            seen.add((label(d,h,m),label(g,h,m)))
    assert seen==target,(h,m,target-seen,seen-target)
    total+=len(seen);case_no+=1
print("finite divisibility tests / realized panel pairs:",case_no,total)
