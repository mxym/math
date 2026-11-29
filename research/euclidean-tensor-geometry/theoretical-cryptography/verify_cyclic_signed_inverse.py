#!/usr/bin/env python3
"""Exact graph and inverse checks for the cap-free cyclic-clock construction."""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run without -O")


class Q:
    """a+b sqrt(2), with exact rational coordinates."""
    __slots__ = ("a", "b")

    def __init__(self, a=0, b=0):
        self.a, self.b = F(a), F(b)

    @staticmethod
    def cast(x):
        return x if isinstance(x, Q) else Q(x)

    def __bool__(self):
        return bool(self.a or self.b)

    def __eq__(self, y):
        y = Q.cast(y)
        return self.a == y.a and self.b == y.b

    def __neg__(self):
        return Q(-self.a, -self.b)

    def __add__(self, y):
        y = Q.cast(y)
        return Q(self.a + y.a, self.b + y.b)

    __radd__ = __add__

    def __sub__(self, y):
        return self + (-Q.cast(y))

    def __mul__(self, y):
        y = Q.cast(y)
        if not self.b:
            return Q(self.a * y.a, self.a * y.b)
        if not y.b:
            return Q(self.a * y.a, self.b * y.a)
        return Q(self.a * y.a + 2 * self.b * y.b,
                 self.a * y.b + self.b * y.a)

    __rmul__ = __mul__

    def inv(self):
        if not self.b:
            return Q(1 / self.a)
        d = self.a * self.a - 2 * self.b * self.b
        return Q(self.a / d, -self.b / d)

    def positive(self):
        if self.a >= 0 and self.b >= 0:
            return bool(self)
        if self.a <= 0 and self.b <= 0:
            return False
        if self.a > 0:
            return self.a * self.a > 2 * self.b * self.b
        return self.a * self.a < 2 * self.b * self.b


ZERO, ONE, MINUS = Q(), Q(1), Q(-1)
INV_SQRT2 = Q(0, F(1, 2))


def bit(x, i):
    return (x >> i) & 1


def apply_source(n, gates, out):
    """Independent state-vector update of logical H, Z, CCX gates."""
    state = [ZERO] * (1 << n)
    state[0] = ONE
    for g in gates:
        op, i, *args = g
        new = [ZERO] * len(state)
        for x, ax in enumerate(state):
            if not ax:
                continue
            if op == "H":
                new[x & ~(1 << i)] += ax * INV_SQRT2
                new[x | (1 << i)] += ax * INV_SQRT2 * (-1 if bit(x, i) else 1)
            elif op == "Z":
                new[x] = ax * (-1 if bit(x, i) else 1)
            else:
                j, target = args
                assert op == "CCX"
                new[x ^ ((bit(x, i) & bit(x, j)) << target)] = ax
        state = new
    assert sum((x * x for x in state), ZERO) == 1
    p = sum((a * a for x, a in enumerate(state) if bit(x, out)), ZERO)
    assert not p.b
    return p.a


def phase(g, x):
    if g[0] == "angle":
        _, out, a = g
        return 1 - bit(x, out) + bit(x, out) * bit(x, a)
    v = 1
    for i in g[1:]:
        v &= bit(x, i)
    return v


def compiled(gates):
    for g in gates:
        if g[0] == "CCX":
            _, i, j, h = g
            yield ("H", h)
            yield ("sign", i, j, h)
            yield ("H", h)
        elif g[0] == "Z":
            yield ("sign", g[1])
        else:
            yield g


def graph(k, nsrc, gates, out):
    a = nsrc
    n = nsrc + k
    dummy = n - 1 if k == 2 else None
    logical = (list(compiled(gates)) +
               [("angle", out, a), ("H", a), ("sign", out, a), ("H", a)] +
               list(compiled(gates[::-1])))
    logical += [("H", i) for i in range(nsrc + 1) for _ in range(2)]
    slots, pending = [], ()
    for g in logical:
        if g[0] == "H":
            slots.append((g[1], pending, ()))
            pending = ()
        else:
            pending += (g,)
    h, pre, _ = slots[-1]
    slots[-1] = h, pre, pending
    assert len(slots) >= 4 and len(slots) % 2 == 0
    T, D = len(slots), 1 << n
    adj = [{} for _ in range(2 * T * D)]

    def add(u, v, a):
        assert u != v and v not in adj[u] and u not in adj[v] and a in (-1, 1)
        adj[u][v] = adj[v][u] = a

    for t, (h, pre, post) in enumerate(slots):
        flips = [0, 1 << h]
        if dummy is not None:
            assert dummy != h
            flips += [x | (1 << dummy) for x in flips]
        for x in range(D):
            l, r = (2 * t) * D + x, (2 * t + 1) * D + x
            add(l, r, 1)
            for f in flips:
                y = x ^ f
                exponent = bit(x, h) * bit(y, h)
                if dummy is not None:
                    exponent += bit(x, dummy) * bit(y, dummy)
                exponent += sum(phase(g, x) for g in pre)
                exponent += sum(phase(g, y) for g in post)
                add(r, 2 * ((t+1) % T) * D + y, (-1) ** (exponent % 2))

    for u, row in enumerate(adj):
        assert len(row) == 1 + (1 << k)
        assert all((u // D) % 2 != (v // D) % 2 and adj[v][u] == val
                   for v, val in row.items())
    seen, queue = {0}, [0]
    for u in queue:
        for v in adj[u]:
            if v not in seen:
                seen.add(v)
                queue.append(v)
    assert len(seen) == len(adj)
    left = D
    right = next(v for v in adj[left] if v >= 2 * D)
    assert any(v != left and len(set(adj[v]) & set(adj[left])) >= 2
               for v in adj[right])
    return adj, T


def inverse_at_zero(adj, diagonal):
    """Physical signed scalar elimination, no clock gauge, keep just vertex 0."""
    rows = [{v: (MINUS if val > 0 else ONE) for v, val in r.items()} for r in adj]
    for u, row in enumerate(rows):
        row[u] = diagonal
    unused = set(range(1, len(rows)))
    while unused:
        u = min(unused, key=lambda v: (len(rows[v]), v))
        unused.remove(u)
        pivot = rows[u].pop(u)
        assert pivot.positive()
        inverse = pivot.inv()
        near = list(rows[u].items())
        for i, (v, av) in enumerate(near):
            assert rows[v].pop(u) == av
            scale = av * inverse
            for j in range(i + 1):
                w, aw = near[j]
                nextval = rows[v].get(w, ZERO) - scale * aw
                if nextval:
                    rows[v][w] = rows[w][v] = nextval
                else:
                    rows[v].pop(w, None)
                    rows[w].pop(v, None)
        rows[u].clear()
    assert set(rows[0]) == {0} and rows[0][0].positive()
    return rows[0][0].inv()


def moments(adj, order):
    x = [0] * len(adj)
    x[0] = 1
    result = [1]
    for _ in range(order):
        x = [sum(s * x[v] for v, s in row.items()) for row in adj]
        result.append(x[0])
    return result


def main():
    a0 = (("H", 0), ("H", 0))
    a1 = (("H", 0), ("Z", 0), ("H", 0))
    a2 = (("H", 0),)
    a3 = (("H", 0), ("H", 1), ("CCX", 0, 1, 2))
    cases = [(k, 1, a, 0, p) for k in (1, 2)
             for a, p in [(a0, F(0)), (a1, F(1)), (a2, F(1, 2))]]
    cases += [(1, 3, a3, 2, F(1, 4))]
    pairs = {}
    checked_vertices = 0
    for k, n, gates, out, expected in cases:
        p = apply_source(n, gates, out)
        assert p == expected
        adj, T = graph(k, n, gates, out)
        shift = Q(1, 1) if k == 1 else Q(3)
        resistance = T * (1 + INV_SQRT2) if k == 1 else Q(F(3 * T, 2))
        val = inverse_at_zero(adj, shift)
        assert val == resistance * F(1 + p, 4)
        if expected in (0, 1):
            pairs[k, expected] = adj, T
        checked_vertices += len(adj)

    moment_tests = 0
    for k in (1, 2):
        aa, T = pairs[k, F(0)]
        bb, U = pairs[k, F(1)]
        assert T == U
        assert [set(x) for x in aa] == [set(x) for x in bb]
        x, y = moments(aa, 2 * T), moments(bb, 2 * T)
        assert x[:2 * T] == y[:2 * T]
        assert y[2 * T] - x[2 * T] == 2 * (1 << (k * T // 2))
        moment_tests += 2 * T + 1

    # Check a strict version of the uniform Poincare lower bound by an
    # independent physical Schur elimination on one nontrivial input per k.
    for k in (1, 2):
        adj, T = pairs[k, F(1)]
        shift = Q(1, 1) if k == 1 else Q(3)
        assert inverse_at_zero(adj, shift - F(1, 12 * T * T)).positive()

    print("PASS cases=%d physical_vertices=%d moment_values=%d lower_gap_checks=2"
          % (len(cases), checked_vertices, moment_tests))


if __name__ == "__main__":
    main()
