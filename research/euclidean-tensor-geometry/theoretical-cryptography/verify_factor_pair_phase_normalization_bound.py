#!/usr/bin/env python3
"""Verify the sharp three-group phase witness and the small joint gadgets."""
from itertools import product

if not __debug__:
    raise RuntimeError("Run without -O")

ZERO, ONE = (0, 0, 0, 0), (1, 0, 0, 0)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def scale(a, b):
    return tuple(x * b for x in a)


def root(j):
    a = [0] * 4
    j %= 8
    a[j % 4] = 1 if j < 4 else -1
    return tuple(a)


def multiply(a, b):
    out = ZERO
    for j, x in enumerate(a):
        for k, y in enumerate(b):
            out = add(out, scale(root(j + k), x * y))
    return out


def power(a, n):
    out = ONE
    for _ in range(n):
        out = multiply(out, a)
    return out


def acc(items):
    s = ZERO
    for a in items:
        s = add(s, a)
    return s


def cubic(x, y, z):
    return (x & y & z).bit_count() % 2


def pair_phase(x, y, z):
    return -(x.bit_count() + y.bit_count() + z.bit_count()) + 2 * (
        (x & y).bit_count() + (x & z).bit_count() + (y & z).bit_count()
    )


bits = list(product(range(2), repeat=3))
witness_base = scale(add(ONE, root(-1)), 4)  # eight times the mean
for a, b, c in bits:
    assert root(4 * a * b * c + pair_phase(a,b,c)) == root(-((a + b + c) % 2))
for m in range(1, 5):
    cube = list(product(range(1 << m), repeat=3))
    assert acc(root(4 * cubic(x, y, z) + pair_phase(x, y, z)) for x,y,z in cube) == power(witness_base, m)
    for d in range(1 << m):
        active = [x for x in range(1 << m) if x & ~d == 0]
        for l, r in product(active, repeat=2):
            assert sum((-1)**(((l ^ r) & y).bit_count() % 2) for y in active) == (len(active) if l == r else 0)
    if m <= 2:
        for x,y,z in cube:
            phases = [4 * (cubic(x,y,z) + cubic(x^u,y^v,z^w)) + pair_phase(x^u,y^v,z^w) for u,v,w in cube]
            assert acc(root(p) for p in phases) == multiply(root(4*cubic(x,y,z)),power(witness_base,m))
    print(m, "exact sharp witness; active Walsh norm")

for a,b,c in bits:
    count = acc(root(2*(a*b+a*c-a*u+2*v*(u+b+c))) for u,v in product(range(2),repeat=2))
    assert count == scale(root(4*a*b*c),2)

# For one auxiliary, the unnormalized outputs 1+i^L have equimodulus
# only in two possible nonzero regimes. Divide by the fixed entry and
# test that their normalized phase has vanishing mixed third difference.
survivors=0
for ell in product(range(4),repeat=4):
    phases=[sum(ell[j]*t for j,t in enumerate((1,a,b,c)))%4 for a,b,c in bits]
    if all(p==0 for p in phases):
        rel=[0]*8
    elif all(p%2 for p in phases):
        rel=[-int(p==3)+int(phases[0]==3) for p in phases]
    else:
        continue
    survivors+=1
    assert sum(((-1)**(3-a-b-c))*r for (a,b,c),r in zip(bits,rel))%4==0
assert survivors==17
print("two-auxiliary formula and one-auxiliary obstruction; all exact checks PASS")
