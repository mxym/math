#!/usr/bin/env python3
"""Exact controls for Laurent support congruences and Gaussian prime slopes."""
from itertools import combinations, product
from math import gcd
from random import Random


def coppows(x, y, p):
    if not x and not y:
        return 100
    h=0
    while x%p==0 and y%p==0:
        x//=p; y//=p; h+=1
    return h


def multiply(P,Q,p):
    R={}
    for (u,v),a in P.items():
        for (s,t),b in Q.items():
            z=(u+s,v+t)
            R[z]=(R.get(z,0)+a*b)%p
    return {u:c for u,c in R.items() if c}


def depth(S,vp):
    a,b=min(S)
    return min(vp(x-a,y-b) for x,y in S)


def setup(p):
    # Distinct primitive directions, with many tested p-divisible
    # projections as well as independently sheared coordinate kernels.
    dirs=[(1,i) for i in range(-3,4)]
    dirs += [(i,1) for i in (0,2,3,4,p,p*p,p*p*p)]
    dirs=tuple(sorted(set(x for x in dirs if gcd(*x)==1)))
    fs=[{(0,0):1,u:c} for u,c in product(dirs,range(1,p))]
    return fs


def vp1(x,p):
    if not x:return 100
    n=0
    while x%p==0:
        x//=p;n+=1
    return n


def gaussian_mul(z,w):
    a,b=z;c,d=w
    return (a*c-b*d,a*d+b*c)


def gaussian_depth(x,y,sign):
    if not x and not y:
        return 100
    # Divide by (2+sign*i), a distinct prime over 5.
    n=0
    while (2*x+sign*y)%5==0 and (2*y-sign*x)%5==0:
        x,y=(2*x+sign*y)//5,(2*y-sign*x)//5
        n+=1
    return n


tests=congruent=high=pt=0
for p in (2,3,5,7):
    rng=Random(147223+p)
    factors=setup(p)
    for _ in range(380):
        chosen=rng.sample(factors,rng.randrange(2,7))
        full={(0,0):1}
        for f in chosen:
            full=multiply(full,f,p)
        # Prime-power-index chains need not be coordinate axes; taking
        # the min of valuations of two forms tests intersection kernels.
        forms=[(1,0),(0,1),(1,1),(1,-1),(p,1),
               (1,rng.randrange(-15,16))]
        valuations=[lambda x,y,a=a,b=b:vp1(a*x+b*y,p) for a,b in forms]
        valuations += [lambda x,y: coppows(x+y,(p+1)*x-y,p)]
        if p==5:
            valuations += [lambda x,y,s=s:gaussian_depth(x,y,s) for s in (-1,1)]
        for v in valuations:
            z=depth(full,v)
            assert z==min(depth(f,v) for f in chosen)
            tests+=1;congruent+=z>=1;high+=z>=2
    # An actual p-th power is a guard: repeated factors invalidate
    # the squarefree inheritance used by the proof.
    f={(0,0):1,(1,0):1}
    z={(0,0):1}
    for _ in range(p):z=multiply(z,f,p)
    assert z=={(0,0):1,(p,0):1}
    assert depth(f,lambda x,y:vp1(x,p))==0
    assert depth(z,lambda x,y:vp1(x,p))==1
    pt+=1

# Both complex embeddings of an algebraic eigenvalue have the same
# archimedean modulus while its two p-adic slopes are different.
# On exponent coordinates this operator is multiplication by alpha.
shift_tests=0
for a,b in product(range(5),repeat=2):
    if a==b:continue
    α=(1,0)
    for _ in range(a): α=gaussian_mul(α,(2,1))
    for _ in range(b): α=gaussian_mul(α,(2,-1))
    assert gaussian_depth(*α,1)==a
    assert gaussian_depth(*α,-1)==b
    assert sum(x*x for x in α)==5**(a+b)
    for z in ((1,0),(1,2),(2,1),(5,0),(7,-1),(15,10)):
        Z=gaussian_mul(α,z)
        for sign in (-1,1):
            assert gaussian_depth(*Z,sign)==gaussian_depth(*z,sign)+gaussian_depth(*α,sign)
            shift_tests+=1

assert high
print("Squarefree support inheritance tests / positive depth / depth at least two / power guards:",tests,congruent,high,pt)
print("Gaussian equal-modulus distinct-place exact shift tests:",shift_tests)
