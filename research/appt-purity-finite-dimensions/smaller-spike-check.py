#!/usr/bin/env python3
"""Exact Bernstein test for the remaining scalar inequality in smaller-spike.md."""
from itertools import product
from math import comb, lcm


class Poly(dict):
    def __init__(self, data=0):
        if isinstance(data, int):
            data = {(0, 0, 0): data}
        super().__init__((k, v) for k, v in data.items() if v)

    def __add__(self, other):
        a = dict(self)
        for k, v in Poly(other).items():
            a[k] = a.get(k, 0) + v
        return Poly(a)

    __radd__ = __add__

    def __sub__(self, other):
        return self + (-1)*other

    def __rsub__(self, other):
        return other + (-1)*self

    def __mul__(self, other):
        a = {}
        for (i, j, k), v in self.items():
            for (r, s, t), w in Poly(other).items():
                key = i+r, j+s, k+t
                a[key] = a.get(key, 0) + v*w
        return Poly(a)

    __rmul__ = __mul__

    def __pow__(self, n):
        assert n >= 0
        a = Poly(1)
        for _ in range(n):
            a = a*self
        return a


def polynomials(case):
    x, y, l = (Poly({k: 1}) for k in [(1, 0, 0), (0, 1, 0), (0, 0, 1)])
    # P = 2p, Z = 9z. C,D,J,G,Q include a common factor of 81.
    P, Z = (x, 2*x*y) if case == 0 else (x*y, 2*x)
    B = 2-P
    C, D, J = 81+Z**2, 2*(81-Z**2), 18*Z
    G = 2*J*l
    Q = D+G
    lo = 8*C**2-D*B*(2*C+P*D)
    hi = (2*B**2*D*(C*D-J*Q)*(8*C*(C*Q-J*D)-P*D*Q*(B*D+2*G))
          -C*Q*(B*D-2*G)*(B*D+2*G)*(B*D-4*J)**2)
    if any(i < 2 for i, j, k in hi):
        raise ArithmeticError("missing common factor")
    return lo, Poly({(i-2, j, k): v for (i, j, k), v in hi.items()})


def lines(coeff, dims, axis, fn):
    # Apply a 1D linear transformation on every parallel coefficient line.
    out = [{} for _ in range(len(fn([0]*(dims[axis]+1))))]
    ranges = [range(d+1) if i != axis else range(1) for i, d in enumerate(dims)]
    for a in product(*ranges):
        indices = [a[:axis]+(j,)+a[axis+1:] for j in range(dims[axis]+1)]
        for dest, row in zip(out, fn([coeff.get(k, 0) for k in indices])):
            dest.update(zip(indices, row))
    return out


def bernstein(f):
    dims = tuple(max(k[i] for k in f) for i in range(3))
    for axis, d in enumerate(dims):
        scale = lcm(*(comb(d, j) for j in range(d+1)))
        table = [[comb(i, j)*(scale//comb(d, j)) for j in range(i+1)]
                 for i in range(d+1)]

        def convert(row):
            return [[sum(x*y for x, y in zip(r, row)) for r in table]]

        f, = lines(f, dims, axis, convert)
    return f, dims


def halves(row):
    low, high = [], []
    while row:
        m = len(row)-1
        low.append(row[0] << m)
        high.append(row[-1] << m)
        row = [x+y for x, y in zip(row, row[1:])]
    return low, high[::-1]


def verify(a, b, depth=0, path=()):
    if min(a[0].values()) > 0:
        return 1, 0, depth
    if min(b[0].values()) > 0:
        return 0, 1, depth
    if depth >= 36:
        raise ArithmeticError(("unresolved", path))
    axis = depth % 3
    subdiv_a, subdiv_b = (lines(c, dims, axis, halves) for c, dims in (a, b))
    part = [verify((subdiv_a[j], a[1]), (subdiv_b[j], b[1]), depth+1, path+(j,))
            for j in (0, 1)]
    return (part[0][0]+part[1][0], part[0][1]+part[1][1],
            max(part[0][2], part[1][2]))


if __name__ == "__main__":
    for n in (0, 1):
        first, second = map(bernstein, polynomials(n))
        a, b, depth = verify(first, second)
        print(f"case {n}, degrees {first[1]} and {second[1]}")
        print(f"  leaves by first test {a}, by second test {b}, max depth {depth}")
