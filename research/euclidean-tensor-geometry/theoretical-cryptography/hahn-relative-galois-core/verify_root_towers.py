#!/usr/bin/env python3
"""Exact checks of formal additive and tame actions in finite root towers."""
from itertools import product

PANELS = (
    (3, (0, 1)),
    (5, (0, 1)),
    (7, (0, 1)),
    (2, (1, 1, 1)),
    (2, (1, 1, 0, 1)),
    (3, (1, 0, 1)),
    (2, (1, 1, 0, 0, 1)),
)

class Field:
    def __init__(self, p, irred):
        self.p, self.f, self.irred = p, len(irred) - 1, irred
        self.q = p ** self.f
        self.ds = [tuple((a // p ** j) % p for j in range(self.f))
                   for a in range(self.q)]

    def pack(self, a):
        return sum((x % self.p) * self.p ** j
                   for j, x in enumerate(a[:self.f]))

    def add(self, a, b):
        return self.pack([x + y for x, y in zip(self.ds[a], self.ds[b])])

    def minus(self, a):
        return self.pack([-x for x in self.ds[a]])

    def mul(self, a, b):
        r = [0] * (2 * self.f - 1)
        for i, x in enumerate(self.ds[a]):
            for j, y in enumerate(self.ds[b]):
                r[i + j] += x * y
        for j in range(len(r) - 1, self.f - 1, -1):
            t = r[j] % self.p
            for i, c in enumerate(self.irred[:-1]):
                r[j - self.f + i] -= t * c
        return self.pack(r)

    def power(self, a, n):
        if n < 0:
            assert a
            n %= self.q - 1
        r = 1
        while n:
            if n % 2:
                r = self.mul(r, a)
            a = self.mul(a, a)
            n //= 2
        return r

class Tower:
    """The formal algebra with r invertible and X^q-X=r^-1."""
    def __init__(self, f):
        self.f = f
        self.q = f.q

    def add(self, a, b):
        z = dict(a)
        for k, v in b.items():
            z[k] = self.f.add(z.get(k, 0), v)
        return {k: v for k, v in z.items() if v}

    def scale(self, a, c):
        return {k: self.f.mul(v, c) for k, v in a.items() if v and c}

    def mult(self, a, b):
        buf = {}
        def accum(i, j, c):
            if not c:
                return
            if j >= self.q:
                accum(i, j - self.q + 1, c)
                accum(i - 1, j - self.q, c)
            else:
                buf[i, j] = self.f.add(buf.get((i, j), 0), c)
        for (i, j), x in a.items():
            for (k, l), y in b.items():
                accum(i+k, j+l, self.f.mul(x, y))
        return {k:v for k,v in buf.items() if v}

    def pow(self, a, n):
        z = {(0,0): 1}
        for _ in range(n):
            z = self.mult(z, a)
        return z

    def eval_auto(self, z, alpha, b):
        # r -> alpha r; X -> alpha^-1 X + b
        x = {(0, 1): self.f.power(alpha, -1)}
        if b:
            x[0, 0] = b
        ans = {}
        for (i, j), c in z.items():
            c = self.f.mul(c, self.f.power(alpha, i))
            ans = self.add(ans, self.mult({(i, 0): c}, self.pow(x, j)))
        return ans

def formal_checks():
    panels = tie = relations = trace_rows = pairs = 0
    r, x, r_inv = {(1,0):1}, {(0,1):1}, {(-1,0):1}
    for p, irred in PANELS:
        f = Field(p, irred)
        tq = Tower(f)
        q = f.q
        assert all(f.mul(a, f.power(a, -1)) == 1 for a in range(1, q))
        for beta in range(1, q):
            # Tr(beta X)^p-Tr(beta X)=beta/r, because beta^q=beta.
            bx = tq.scale(x, beta)
            z = {}
            for j in range(f.f):
                z = tq.add(z, tq.pow(bx, p**j))
            assert tq.add(tq.pow(z, p), tq.scale(z, f.minus(1))) == tq.scale(r_inv, beta)
            trace_rows += 1
            for b in range(q):
                u = 0
                v = f.mul(beta, b)
                for j in range(f.f):
                    u = f.add(u, f.power(v, p**j))
                expect = tq.add(z, {(0,0):u})
                assert tq.eval_auto(z, 1, b) == expect
                tie += 1
        for m in range(1, q):
            if (q-1) % m:
                continue
            roots = [a for a in range(1, q) if f.power(a, m) == 1]
            assert len(roots) == m
            panels += 1
            seen = set()
            for a, b in product(roots, range(q)):
                ar, ax = tq.eval_auto(r, a, b), tq.eval_auto(x, a, b)
                inv_ar = tq.eval_auto(r_inv, a, b)
                assert tq.mult(ar, inv_ar) == {(0,0):1}
                assert tq.add(tq.pow(ax, q), tq.scale(ax, f.minus(1))) == inv_ar
                seen.add((tuple(sorted(ar.items())), tuple(sorted(ax.items()))))
                relations += 1
            assert len(seen) == q*m
            for a, b in product(roots, range(q)):
                # sigma_a tau_b sigma_a^-1 sends X to X+ab.
                result = tq.eval_auto(tq.eval_auto(tq.eval_auto(
                    x, f.power(a, -1), 0), 1, b), a, 0)
                assert result == tq.eval_auto(x, 1, f.mul(a,b))
                pairs += 1
    return panels, relations, trace_rows, tie, pairs

def main():
    print("Finite field/tame order panels, formal relations, trace rows, trace translates, conjugations:",
          *formal_checks())

if __name__ == "__main__":
    main()
