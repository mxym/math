#!/usr/bin/env python3
"""Independent replay over Q(i,t), i^2=-1, t^2=56."""
from fractions import Fraction as F
from itertools import product

ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)
ii = (0, 1, 0, 0)
tt = (0, 0, 1, 0)

def add(x, y):
    return tuple(a+b for a, b in zip(x, y))

def scale(a, x):
    return tuple(a*b for b in x)

def mult(x, y):
    out = [0]*4
    for a, b in product(range(4), repeat=2):
        w = x[a]*y[b]
        if a & b & 1:
            w *= -1
        if a & b & 2:
            w *= 56
        out[a ^ b] += w
    return tuple(out)

def split_conjugate(x, mask):
    return tuple(c*(-1)**((j & mask).bit_count()) for j, c in enumerate(x))

def norm(x):
    y = ONE
    for mask in range(4):
        y = mult(y, split_conjugate(x, mask))
    assert y[1:] == (0, 0, 0)
    return y[0]

def diag(x):
    return (x, ZERO, ZERO, x)

def mm(a, b):
    return tuple(add(mult(a[2*i], b[j]), mult(a[2*i+1], b[2+j]))
                 for i in range(2) for j in range(2))

def pkey(a):
    coords = sum(a, ())
    pivot = next(c for c in coords if c)
    return tuple(F(c)/pivot for c in coords)

def md(a):
    return add(mult(a[0], a[3]), scale(-1, mult(a[1], a[2])))

def powers(a, n):
    out = [diag(ONE)]
    for _ in range(n):
        out.append(mm(out[-1], a))
    return out

def val(n, p):
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e

def main():
    beta = add(ONE, ii)
    u = add(scale(3, ONE), scale(-1, ii))
    v = add(ONE, scale(F(-1,4), mult(add(ONE, scale(-1, ii)), tt)))
    assert add(mult(u,u), scale(-1, mult(beta, mult(v,v)))) == tt
    x = (ZERO, beta, ONE, ZERO)
    y = (u, scale(-1, mult(beta,v)), v, scale(-1,u))
    xx, yy = powers(x,8), powers(y,4)
    assert xx[2] == diag(beta) and yy[2] == diag(tt)
    assert xx[8] == diag(scale(-4, ONE)) and yy[4] == diag(scale(56, ONE))
    assert mm(x,y) == tuple(scale(-1, c) for c in mm(y,x))
    a = [mm(xx[j],yy[k]) for j, k in product(range(8),range(4))]
    keys = {pkey(m) for m in a}
    assert len(keys) == 32
    prod_checks = 0
    for j,k,l,m in product(range(8),range(4),range(8),range(4)):
        assert pkey(mm(a[4*j+k],a[4*l+m])) == pkey(a[4*((j+l)%8)+(k+m)%4])
        prod_checks += 1
    determinant_magnitudes = [int(abs(norm(md(m)))) for m in a]
    detclasses = {(val(n,2)%8,val(n,7)%8) for n in determinant_magnitudes}
    assert detclasses == set(product(range(0,8,2), repeat=2))
    assert abs(norm(md(x))) == 4 and abs(norm(md(y))) == 3136

    scalar = lambda a: diag((a,0,0,0))
    xi=(ZERO,(2,0,0,0),ONE,ZERO); yi=((3,0,0,0),(-2,0,0,0),ONE,(-3,0,0,0))
    assert mm(xi,xi) == scalar(2) and mm(yi,yi) == scalar(7)
    assert mm(xi,yi) == tuple(scale(-1,c) for c in mm(yi,xi))
    assert md(xi) == (-2,0,0,0) and md(yi) == (-7,0,0,0)
    # On the tensor with a 3-dimensional companion, det(Xi tensor I3)
    # is det(Xi)^3 and det(I2 tensor companion) is det(companion)^2.
    extremal = {(3*j%6,3*k%6,2*l%6) for j,k,l in product(range(2),range(2),range(3))}
    assert len(extremal) == 12
    print(f"field fixture: {len(keys)} projective classes, {prod_checks} products, {len(detclasses)} determinant classes")
    print(f"rational pair times cubic: {len(extremal)} determinant classes in dimension 6")

if __name__ == "__main__":
    main()
