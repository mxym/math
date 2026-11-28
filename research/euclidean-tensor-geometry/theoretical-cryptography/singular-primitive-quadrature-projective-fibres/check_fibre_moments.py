from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, prod


def mobs(n):
    result = [0,1]+[0]*max(0,n-1)
    for a in range(2,n+1):
        result[a] = -sum(result[b] for b in range(1,a) if a%b==0)
    return result


mu = mobs(128)


def off_prefix(bounds, k):
    return prod(2*t+1 for t in bounds)-prod(2*t+1 for t in bounds[:k])


def primitive_outside(bounds, k):
    return sum(mu[a]*off_prefix([t//a for t in bounds],k)
               for a in range(1,max(bounds[k:],default=0)+1))


def multiplicities(bounds,k):
    stop = max(bounds[k:],default=0)
    shells = [primitive_outside([t//m for t in bounds],k) for m in range(1,stop+1)]
    return {m:a-b for m,(a,b) in enumerate(zip(shells,shells[1:]+[0]),1) if a!=b}


cases = moments = atom_counts = 0
for lengths in ((4,7), (9,4), (11,9), (6,6,8), (4,7,3), (5,3,2,4), (4,4,3,7)):
    for k in range(len(lengths)):
        direct = Counter()
        for x in product(*(range(-n,n+1) for n in lengths)):
            if not any(x[k:]):
                continue
            g = gcd(*x)
            u = tuple(a//g for a in x)
            m = min(n//abs(v) for n,v in zip(lengths,u) if v)
            direct[m,g] += 1
        shells = multiplicities(lengths,k)
        predicted = {(m,j):v for m,v in shells.items() for j in range(1,m+1)}
        assert dict(direct) == predicted
        assert sum(direct.values()) == off_prefix(lengths,k)
        for q in (1,2,3):
            assert sum(m**q*v for (m,g),v in direct.items()) == sum(m**(q+1)*v for m,v in shells.items())
            moments += 1
        atom_counts += len(direct)
        cases += 1

offsets = 0
for d,a,c in product((2,3,4),(2,3,5,8,13),(1,2,3)):
    p = (2*a+1)**(d-1)
    j = p*c
    b = 1 << j
    n = (2*b+1)*p-1
    mass = F(2*b,n)
    # The exact axis contribution is (mass*j)*log(2).
    assert 0<c-mass*j<F(c,2*b)
    outside = multiplicities((b,)+(a,)*(d-1),1)
    assert sum(m*w for m,w in outside.items()) == n-2*b
    offsets += 1

dyadic_shells = 0
for k,r in product((2,3,4),(8,16,32,64,128)):
    observed = primitive_outside((r,)*k,0)-primitive_outside((r//2,)*k,0)
    upper_removed = (2*r+1)**(k-1)
    # Any subspace of dimension <=k-1 projects injectively onto some k-1 axes.
    assert observed-upper_removed > F(r**k,4)
    dyadic_shells += 1


@lru_cache(None)
def log_signature(n):
    out = {}
    p = 2
    while p*p <= n:
        while n%p==0:
            n //= p
            out[p] = out.get(p,0)+1
        p += 1
    if n>1:
        out[n] = out.get(n,0)+1
    return out


def add_log(out, multiplier, positive_rational):
    for u, sign in ((positive_rational.numerator,1),(positive_rational.denominator,-1)):
        for p,power in log_signature(u).items():
            out[p] += sign*power*multiplier


weighted = weighted_rays = 0
for a,b in product(range(3,7),range(4,9)):
    g = defaultdict(list)
    norm = lambda x,y: max(F(abs(x),a), F(abs(y),b))
    for x,y in product(range(-a,a+1),range(-b,b+1)):
        h = gcd(x,y)
        if h and norm(x,y)<1:
            w = (1-norm(x,y))*(1+F(x,2*a))
            g[x//h,y//h].append(w)
    z = sum(sum(v) for v in g.values())
    direct, off, axis = defaultdict(F), defaultdict(F), defaultdict(F)
    for u,v in g.items():
        w = sum(v)
        for leaf in v:
            add_log(direct,leaf/z,w/leaf)
        # Select both signs of the same shortest line, including a tied minimum.
        short = (1,0) if a>=b else (0,1)
        target = axis if u in (short,tuple(-x for x in short)) else off
        add_log(target,w/z,w)
        for leaf in v:
            add_log(target,-leaf/z,leaf)
    assert all(direct[k]==off[k]+axis[k] for k in direct.keys()|off.keys()|axis.keys())
    assert any(axis.values()) and any(off.values())
    weighted += 1
    weighted_rays += len(g)

print('boxes / joint atoms / exact moments / huge-axis offsets / dyadic shells / weighted panels / weighted rays:',
      cases,atom_counts,moments,offsets,dyadic_shells,weighted,weighted_rays)
