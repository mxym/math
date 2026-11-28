"""Exact arithmetic on a fixed real cubic example, no external input."""
from collections import deque
from itertools import product

ONE, TH, TH2 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
F = (-1, -2, 1)
def mul(a, b):
    c = [0]*5
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    for i in (4, 3):
        for j, x in enumerate(F):
            c[i-3+j] -= c[i]*x
    return tuple(c[:3])
def add(*args):
    return tuple(map(sum, zip(*args)))
def scale(k, a):
    return tuple(k*x for x in a)
def det(cols):
    a,b,c = cols
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
          - a[1]*(b[0]*c[2]-b[2]*c[0])
          + a[2]*(b[0]*c[1]-b[1]*c[0]))
def norm(a):
    return det((a, mul(a, TH), mul(a, TH2)))
u, ui = TH, (-2, 1, 1)
v = add(mul(u, u), (-2, 0, 0))
def sigma(a):
    return add(scale(a[0], ONE), scale(a[1], v), scale(a[2], mul(v, v)))
vi = sigma(ui)
def power(a, ai, k):
    if k < 0:
        a,k = ai,-k
    out = ONE
    for _ in range(k):
        out = mul(out, a)
    return out
def elem(i, j, sign=1):
    return scale(sign, mul(power(u, ui, i), power(v, vi, j)))
def shifted(a):
    return abs(norm(add(a, (-1, 0, 0))))
assert norm(u) == norm(v) == 1
assert mul(u,ui) == mul(v,vi) == ONE
assert add(mul(mul(v,v),v),mul(v,v),scale(-2,v),(-1,0,0)) == (0,0,0)
assert sigma(sigma(sigma(u))) == u and sigma(u) != u
assert (1**2*(-2)**2-4*(-2)**3-4*1**3*(-1)-27*(-1)**2+18*1*(-2)*(-1)) == 49

moves = ((2,0,1), (0,3,1), (1,1,1), (-1,-1,1), (0,0,-1))
todo = deque([(0,0,1)])
seen = {(0,0,1)}
field_keys = set()
while todo:
    i,j,sgn = todo.popleft()
    field_keys.add(elem(i,j,sgn))
    for a,b,s in moves:
        h,k = i+a,j+b
        q,rr = divmod(h,2)
        t,ss = divmod(k,3)
        exact = mul(mul(elem(i,j,sgn),elem(a,b,s)),elem(-2*q,-3*t))
        ans = rr,ss,sgn*s
        assert exact == elem(*ans)
        if ans not in seen:
            seen.add(ans); todo.append(ans)
assert seen == set(product(range(2), range(3), (-1,1)))
assert len(field_keys) == 12
values = tuple(shifted(elem(*xyz)) for xyz in ((2,0,-1),(1,4,1),(2,5,1)))
assert values == (13,29,43)
print("PASS: cyclic cubic units, six logarithmic cosets, twelve exact representatives")
print("PASS: three fixed shifted norms =", values)
common = tuple(abs(norm(add(u,(-g,0,0)))) for g in (2,3,4))
assert common == (7,29,71)
print("PASS: one common cubic unit, three shifts =", common)
