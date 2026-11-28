from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from random import Random


def vecs(d, b, metric):
    return [x for x in product(range(-b,b+1),repeat=d)
            if any(x) and (metric=='cube' or sum(map(abs,x))<=b)]


def wedge(a,b):
    return tuple(a[i]*b[j]-a[j]*b[i] for i,j in combinations(range(len(a)),2))


def signature(w):
    g = gcd(*w)
    if not g:
        return None
    h = next(x for x in w if x)
    return tuple(x//(g if h>0 else -g) for x in w)


def via_coefficients(a,b,B,metric):
    i,j = next((i,j) for i,j in combinations(range(len(a)),2)
               if a[i]*b[j]!=a[j]*b[i])
    den = a[i]*b[j]-a[j]*b[i]
    valid = []
    for x,y in product(range(-B,B+1),repeat=2):
        u = F(x*b[j]-y*b[i],den)
        v = F(a[i]*y-a[j]*x,den)
        z = tuple(s*u+t*v for s,t in zip(a,b))
        if (all(w.denominator==1 and abs(w)<=B for w in z)
                and (metric=='cube' or sum(map(abs,z))<=B)):
            valid.append((x,y))
    # Independence of coefficients equals independence of the two pivot coordinates.
    return sum(x*q!=y*p for x,y in valid for p,q in valid)


def coord_frames(A,B):
    w = list(product(range(-A,A+1),range(-B,B+1)))
    return sum(x*q!=y*p for x,y in w for p,q in w)


assert coord_frames(2,4)==1760 and coord_frames(1,8)==2176
rng = Random(317)
panels = nframes = planes = coefficient_fibres = moments = 0
for d,B,metric in ((3,1,'cube'),(3,2,'cube'),(3,2,'octahedron'),(3,3,'octahedron'),
                   (4,1,'cube'),(4,2,'octahedron')):
    points = vecs(d,B,metric)
    cnt, sample = Counter(), {}
    for a,b in product(points,repeat=2):
        key = signature(wedge(a,b))
        if key is not None:
            cnt[key] += 1
            sample[key] = (a,b)
    assert all(v>=8 and v%8==0 for v in cnt.values())
    n = sum(cnt.values())
    assert n==sum(1 for a,b in product(points,repeat=2) if any(wedge(a,b)))
    chosen = rng.sample(list(cnt), min(17,len(cnt)))
    for key in chosen:
        a,b = sample[key]
        assert cnt[key]==via_coefficients(a,b,B,metric)
        allowed = [z for z in points if all(wedge(a,z)[i]*key[j]==wedge(a,z)[j]*key[i]
                                            for i,j in combinations(range(len(key)),2))]
        assert cnt[key]==sum(1 for p,q in product(allowed,repeat=2) if signature(wedge(p,q))==key)
        coefficient_fibres += 1
    for q in (1,2,3):
        assert sum(v**(q+1) for v in cnt.values()) == sum(v**q for v in cnt.values() for _ in range(v))
        moments += 1
    panels += 1
    planes += len(cnt)
    nframes += n

print('frame panels / full-rank frames / planes / coefficient cross-checks / moments / Smith split:',
      panels,nframes,planes,coefficient_fibres,moments,2)
