#!/usr/bin/env python3
"""Exact physical-graph audit of the unsigned square-cell and integer variants."""
from fractions import Fraction as F

from verify_cyclic_signed_inverse import INV_SQRT2, Q, apply_source, graph

if not __debug__:
    raise RuntimeError("Run without -O")

C, D = Q(2, 1), Q(1, -2)


class R:
    """a+b*z, a,b in Q(sqrt(2)), z^2=C*z+D, z in (27/10,14/5)."""
    __slots__ = ("a", "b")

    def __init__(self, a=0, b=0):
        self.a, self.b = Q.cast(a), Q.cast(b)

    @staticmethod
    def cast(x):
        return x if isinstance(x, R) else R(x)

    def __bool__(self):
        return bool(self.a or self.b)

    def __eq__(self, x):
        x = R.cast(x)
        return self.a == x.a and self.b == x.b

    def __add__(self, x):
        x = R.cast(x)
        return R(self.a + x.a, self.b + x.b)

    __radd__ = __add__

    def __neg__(self):
        return R(-self.a, -self.b)

    def __sub__(self, x):
        return self + (-R.cast(x))

    def __mul__(self, x):
        x = R.cast(x)
        if not self.b:
            return R(self.a*x.a, self.a*x.b)
        if not x.b:
            return R(self.a*x.a, self.b*x.a)
        bb = self.b*x.b
        return R(self.a*x.a + D*bb, self.a*x.b + self.b*x.a + C*bb)

    __rmul__ = __mul__

    def inv(self):
        if not self.b:
            return R(self.a.inv())
        den = (self.a*self.a + C*self.a*self.b - D*self.b*self.b).inv()
        return R((self.a+C*self.b)*den, -self.b*den)

    def positive(self):
        if not self.b:
            return self.a.positive()
        x = -self.a*self.b.inv()
        if (Q(F(27, 10))-x).positive():
            larger = True
        elif (x-Q(F(14, 5))).positive():
            larger = False
        else:
            test = x*x-C*x-D
            assert test
            larger = not test.positive()
        return self.b.positive() == larger


Z = R(0, 1)
assert (Z-R(F(27, 10))).positive() and (R(F(14, 5))-Z).positive()
assert (Z-R(Q(0, 1)))*(Z-R(2)) == 1


def add(adj, a, b):
    assert a != b and b not in adj[a] and a not in adj[b]
    adj[a].add(b)
    adj[b].add(a)


def check_graph(adj, degree):
    for u, row in enumerate(adj):
        assert len(row) == degree
        assert all(v != u and u in adj[v] and not adj[v] & row for v in row)
    same = False
    col, queue = {0: 0}, [0]
    for v in queue:
        for w in adj[v]:
            if w not in col:
                col[w] = col[v] ^ 1
                queue.append(w)
            elif col[w] == col[v]:
                same = True
    assert len(queue) == len(adj) and same
    assert any(len(adj[a] & adj[b]) >= 2 for row in adj for a in row for b in row if a < b)


def physical_cubic(base, T):
    N = len(base)
    D0 = N // (2*T)
    adj = [set() for _ in range(4*N)]
    inner = 2*N
    for u in range(N):
        add(adj, inner+2*u, inner+2*u+1)
        for s in (0, 1):
            add(adj, 2*u+s, inner+2*u+s)
        for v, h in base[u].items():
            if u >= v:
                continue
            if u//(2*D0) == v//(2*D0):
                for s in (0, 1):
                    add(adj, inner+2*u+s, inner+2*v+s)
            else:
                h = int(h < 0)
                for s in (0, 1):
                    add(adj, 2*u+s, 2*v+(s ^ h))
    check_graph(adj, 3)
    return adj


def inverse(rows, diag):
    """Eliminate scalar vertices of the given full operator (never a clock gauge)."""
    K = type(diag)
    zero = K()
    rows = [{v: K.cast(a) for v, a in row.items()} for row in rows]
    for u, row in enumerate(rows):
        row[u] = diag
    remaining = set(range(1, len(rows)))
    while remaining:
        u = min(remaining, key=lambda i: (len(rows[i]), i))
        remaining.remove(u)
        x = rows[u].pop(u)
        assert x.positive()
        x = x.inv()
        pairs = list(rows[u].items())
        for j, (v, a) in enumerate(pairs):
            assert rows[v].pop(u) == a
            a = a*x
            for i in range(j+1):
                w, b = pairs[i]
                val = rows[v].get(w, zero)-a*b
                if val:
                    rows[v][w] = rows[w][v] = val
                else:
                    rows[v].pop(w, None)
                    rows[w].pop(v, None)
        rows[u].clear()
    assert set(rows[0]) == {0} and rows[0][0].positive()
    return rows[0][0].inv()


def schur_cubic(base, T, eta):
    D0 = len(base)//(2*T)
    b = ((Z+eta)*(Z+eta)-1).inv()
    a = (Z+eta)*b
    rows = [{v: b if u//(2*D0) == v//(2*D0) else R(h if eta == -1 else 1)
             for v, h in row.items()} for u, row in enumerate(base)]
    return rows, a, b


def bit(x, b):
    return (x >> b) & 1


def physical_seven(base, T):
    N = len(base)
    W = N//(2*T)
    rhs = [dict() for _ in range(N)]
    adj = [set() for _ in range(4*N)]
    for u in range(N):
        for a in (0, 1):
            for b in (2, 3):
                add(adj, 4*u+a, 4*u+b)
        for v, h in base[u].items():
            if v <= u:
                continue
            if u//(2*W) == v//(2*W):
                e = 0
            else:
                r, l = (u, v) if (u//W) % 2 else (v, u)
                mask = 0
                for q in base[r]:
                    mask |= (r % W) ^ (q % W)
                bits = [j for j in range(W.bit_length()-1) if bit(mask, j)]
                assert len(bits) == 2
                i, j = bits
                x, y = r % W, l % W
                e = bit(x, i)*bit(y, j) ^ bit(x, j)*bit(y, i) ^ bit(x, j)*bit(y, j)
            h = int(h < 0)
            rhs[u][v] = rhs[v][u] = h, e
            for f in range(4):
                add(adj, 4*u+f, 4*v+(f ^ (h << 1) ^ e))
    check_graph(adj, 7)
    return adj, rhs


def test_hadamard_signs(rhs, T):
    D0 = len(rhs)//(2*T)
    checked = 0
    for u in range(len(rhs)):
        if not (u//D0) % 2:
            continue
        cols = sorted(v for v in rhs[u] if v//(2*D0) != u//(2*D0))
        us = sorted(v for v in rhs[cols[0]] if v//(2*D0) != cols[0]//(2*D0))
        assert len(us) == len(cols) == 4 and u in us
        if u != us[0]:
            continue
        for a in (0, 1):
            gate = [[(-1)**(a*rhs[r][v][0] ^ rhs[r][v][1]) for v in cols]
                    for r in us]
            assert all(sum(x*y for x, y in zip(gate[i], gate[j])) ==
                       (4 if i == j else 0)
                       for i in range(4) for j in range(4))
            checked += 1
    return checked


def main():
    a0 = (("H", 0), ("H", 0))
    a1 = (("H", 0), ("Z", 0), ("H", 0))
    a2 = (("H", 0),)
    a3 = (("H", 0), ("H", 1), ("CCX", 0, 1, 2))
    cubic = [(1, a0, 0), (1, a1, 0), (1, a2, 0), (3, a3, 2)]
    total_c = total_s = n_hadamard = 0
    for n, gates, out in cubic:
        base, T = graph(1, n, gates, out)
        physical = physical_cubic(base, T)
        val = inverse([{j: 1 for j in a} for a in physical], Z)
        rows, ap, _ = schur_cubic(base, T, 1)
        plus = inverse(rows, Z-ap)
        rows, am, bm = schur_cubic(base, T, -1)
        minus = inverse(rows, Z-am)
        p = apply_source(n, gates, out)
        target = (bm.inv()+R(INV_SQRT2))*(T*F(1+p, 4))
        assert minus == target and val == (minus+plus)*F(1, 2)
        assert plus.positive() and (R(F(10, 3))-plus).positive()
        total_c += len(physical)

    for gates in (a0, a1, a2):
        base, T = graph(2, 1, gates, 0)
        physical, pars = physical_seven(base, T)
        val = inverse([{j: 1 for j in a} for a in physical], Q(5))
        info = None
        accum = Q()
        for a in (0, 1):
            for b in (0, 1):
                rows = [{v: (-1)**(a*h ^ b*e) for v, (h, e) in row.items()}
                        for row in pars]
                got = inverse(rows, Q(5 + (-1)**a*(1+(-1)**b)))
                if a == 1 and b == 0:
                    info = got
                else:
                    assert (Q(F(1, 2))-got).positive()
                accum += got
        p = apply_source(1, gates, 0)
        assert info == F(3*T, 2)*F(1+p, 4) and val == accum*F(1, 4)
        total_s += len(physical)
        n_hadamard += test_hadamard_signs(pars, T)

    print("PASS cubic=%d cubic_vertices=%d seven=%d seven_vertices=%d "
          "aux_hadamard_blocks=%d" %
          (len(cubic), total_c, 3, total_s, n_hadamard))


if __name__ == "__main__":
    main()
