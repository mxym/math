"""Verify the three explicit examples of weyl-lines.md with exact arithmetic."""

from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import runpy


def get_checker(d):
    return runpy.run_path(str(Path(__file__).with_name("weyl-" + d + "-check.py")))


def four():
    f = get_checker("four")
    bits = f["BITS"]
    index = f["index"]
    lines = f["lines"]()
    for v, a, b in f["SEEDS"]:
        p = f["bell_weights"](a, b)
        y = [262144 - 65537*x for x in v]
        assert f["dot"](v, y) == -16
        z = [x-2*u for x, u in zip(y, p)]
        out = [2*u for u in p]
        rem = {}
        pairs = {}
        parity = {}
        for r in bits:
            i, j = r
            loc = {(k, l): index(i+2*k, j+2*l) for k, l in bits}
            parity[r] = tuple(sorted(loc.values()))
            rem[r] = sum(z[k] for k in parity[r])
            for d in bits[1:]:
                u, w = d
                for sign in (-1, 1):
                    pairs[r, d, sign] = [loc[k, l] for k, l in bits
                                         if (-1)**((u*l-w*k) % 2) == sign]

        def add(line, coef):
            assert coef >= 0 and line in lines
            for k in line:
                out[k] += coef

        for r in bits:
            for d in bits[1:]:
                s = (r[0] ^ d[0], r[1] ^ d[1])
                if r >= s:
                    continue
                x, y0 = [sum(sign*z[k] for sign in (-1, 1) for k in pairs[t, d, sign])
                         for t in (r, s)]
                m = max(abs(x), abs(y0))
                if not m:
                    continue
                rem[r] -= m
                rem[s] -= m
                for h, j in product((-1, 1), repeat=2):
                    line = tuple(sorted(pairs[r, d, h] + pairs[s, d, j]))
                    add(line, Q((m+h*x)*(m+j*y0), 8*m))
        for r in bits:
            add(parity[r], Q(rem[r], 4))
        assert out == y
    print("Both order-four examples reconstructed by exact line weights and one product.")


def five():
    f = get_checker("five")
    v = f["candidate"]((0, 0, 0, 0, 0, 1))
    y = [(800000-160001*x, 0) for x in v]
    assert sum(x*q[0] for x, q in zip(v, y)) == -25
    add, sub = f["add"], f["sub"]
    # p2 is twice the sum of the two dephased product coefficient vectors.
    p2 = [add(f["weight"](w, i, j) for w in f["PRODUCTS"]["00001"])
          for i, j in f["POINTS"]]
    # Apply (sqrt(5)-1)/4 to p2.
    out = [(Q(5*b-a, 4), Q(a-b, 4)) for a, b in p2]
    z = [sub(x, u) for x, u in zip(y, out)]
    for lines, chosen in zip(f["LINES"], (0, 0, 0, 0, 0, 1)):
        base = add(z[k] for k in lines[chosen])
        for line in lines:
            a, b = sub(add(z[k] for k in line), base)
            c = (Q(a, 5), Q(b, 5))
            assert f["nonnegative"](c)
            for k in line:
                out[k] = add((out[k], c))
    assert out == y
    print("Order-five example reconstructed in Q(sqrt(5)) by lines and two products.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    four()
    five()
