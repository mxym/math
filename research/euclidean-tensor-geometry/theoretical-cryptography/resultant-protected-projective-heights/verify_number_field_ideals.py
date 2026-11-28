#!/usr/bin/env python3
"""Independent quotient-ring and lattice-index checks over Q(sqrt(-5))."""

from fractions import Fraction
from itertools import combinations, product
from math import gcd


def times(x, y):
    a,b = x
    c,d = y
    return a*c-5*b*d, a*d+b*c


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def scale(n, x):
    return n*x[0], n*x[1]


def norm(x):
    return x[0]*x[0]+5*x[1]*x[1]


def values(x):
    return scale(2,x), add(times((1,1), x),(2,0))


def index(items):
    omega = 0,1
    vectors = [y for z in items for y in (z,times(omega,z))]
    return gcd(*(a*d-b*c for (a,b),(c,d) in combinations(vectors,2)))


def image_index_mod4(p, q):
    def reductions(z):
        return {tuple(a%4 for a in times(z,w)) for w in product(range(4),repeat=2)}
    image = {((a+c)%4,(b+d)%4) for (a,b) in reductions(p) for (c,d) in reductions(q)}
    return 16 // len(image)


assert index(values((1,0))) == 2
assert index(z for x in product(range(2),repeat=2) for z in values(x)) == 2
assert all(norm(z) != 2 for z in product(range(-3,4),repeat=2))
quotient_checks = 0
larger_ideals = 0
for x in product(range(-25,26),repeat=2):
    p,q = values(x)
    assert (p[0]-p[1])%2 == 0 and (q[0]-q[1])%2 == 0
    n = index((p,q))
    assert n == image_index_mod4(p,q) and n%2 == 0
    larger_ideals += n > 2
    quotient_checks += 1


line_checks = 0
for a in product(range(-7,8),repeat=2):
    if a == (0,0):
        continue
    # Direct 2x2 determinant for Res(2(b+Ta),(1+omega)(b+Ta)+2).
    lead1,lead2 = scale(2,a),times((1,1),a)
    p,q = values((1,0))
    res = add(times(lead1,q),scale(-1,times(lead2,p)))
    assert res == scale(4,a)
    m = norm(res)
    for j in range(-5,6):
        x = add((1,0),scale(m*j,a))
        vx,vy = values(x)
        assert index((vx,vy)) == 2
        assert vx[0]%4 == p[0]%4 and vx[1]%4 == p[1]%4
        assert vy[0]%4 == q[0]%4 and vy[1]%4 == q[1]%4
        line_checks += 1


def squared_height(x):
    p,q = values(x)
    return Fraction(max(norm(p),norm(q)), index((p,q)))


rounding_checks = 0
points = 0
for n in range(4,53):
    a,b = 2*n-(2*n-1)%4, 2*n-(2*n)%4
    assert n <= a <= 2*n and n <= b <= 2*n
    assert (a%4,b%4) == (1,0) and index(values((a,b))) == 2
    score = squared_height((a,b))
    assert abs(score-72*n*n) <= 300*n
    best = max(squared_height(x) for x in product(range(n,2*n+1),repeat=2))
    assert score <= best and abs(best-72*n*n) <= 300*n
    rounding_checks += 1
    points += (n+1)**2

print(f"quadratic ideal quotient checks {quotient_checks}; larger than fixed ideal norm {larger_ideals}")
print(f"protected quadratic line checks {line_checks}; inner rounding {rounding_checks}; exhaustive points {points}")
