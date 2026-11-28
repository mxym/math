from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import gcd
from random import Random


def rank(rows):
    pivots = {}
    for row in rows:
        v = list(map(F, row))
        for j, u in sorted(pivots.items()):
            if v[j]:
                t = v[j]
                v = [x-t*y for x,y in zip(v,u)]
        for j,x in enumerate(v):
            if x:
                pivots[j] = [y/x for y in v]
                break
    return len(pivots)


def points(B, m):
    d = len(B)
    z, u = [0]*d, [0]*d

    def rec(i):
        if i < 0:
            if any(z):
                yield tuple(z), tuple(u)
            return
        b = B[i][i]
        c = sum(B[i][j]*z[j] for j in range(i+1,d))
        for s in range(-((m+c)//b), (m-c)//b+1):
            z[i], u[i] = s, b*s+c
            yield from rec(i-1)
    return list(rec(d-1))


def norm(u):
    return max(map(abs,u))


@lru_cache(None)
def mu(n):
    p, s = 2, 1
    while p*p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            s = -s
        p += 1
    return -s if n > 1 else s


panels = lattice_points = rays = cuts = weights = ambient_content = 0
rng = Random(312)
for d in (2,3,4):
    for m in range(8,14):
        B = [[(3+rng.randrange(4) if i==j else
              rng.randrange(-4,5) if i<j else 0) for j in range(d)] for i in range(d)]
        data = points(B,m)
        by_ray = defaultdict(list)
        for z,u in data:
            h = gcd(*u)
            by_ray[tuple(v//h for v in u)].append((z,u))
        for same in by_ray.values():
            v, = [u for z,u in same if gcd(*z)==1]
            ambient_content += gcd(*v) > 1
            r = m//norm(v)
            assert sorted(u for z,u in same) == sorted(tuple(j*x for x in v) for j in range(1,r+1))
            rays += 1

        basis = []
        for z,u in sorted(data,key=lambda p:norm(p[1])):
            if rank(basis+[u]) > len(basis):
                basis.append(u)
                if len(basis) == d:
                    break
        assert len(basis) == d
        minima = list(map(norm,basis))
        for k in range(1,d):
            flat = basis[:k]
            outside = [(z,u) for z,u in data if rank(flat+[u])>k]
            assert all(norm(u)>=minima[k] for z,u in outside)
            for t in range(1,m+1):
                observed = [u for z,u in outside if norm(u)<=t]
                assert t>=minima[k] or not observed
                cuts += 1
            for t in (m//2,m-1,m):
                items = [(z,1+sum(x*x for x in u)) for z,u in outside if norm(u)<=t]
                direct = sum(w for z,w in items if gcd(*z)==1)
                inverted = sum(mu(a)*sum(w for z,w in items if all(x%a==0 for x in z))
                               for a in range(1,m+1))
                assert direct == inverted
                weights += 1
        panels += 1
        lattice_points += len(data)

print('sheared panels / lattice points / rays / rank cuts / weighted inversions / nonambient primitives:',
      panels,lattice_points,rays,cuts,weights,ambient_content)
