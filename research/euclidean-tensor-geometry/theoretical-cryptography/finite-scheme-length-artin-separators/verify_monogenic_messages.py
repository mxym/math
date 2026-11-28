"""Exact small tensor-algebra oracle versus separator type messages."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from random import Random


def rank(rows):
    piv = {}
    for row in rows:
        v = {i: Q(x) for i, x in row.items() if x}
        while v:
            j = min(v)
            if j not in piv:
                a = v[j]
                piv[j] = {k: b / a for k, b in v.items()}
                break
            a = v[j]
            for k, b in piv[j].items():
                c = v.get(k, 0) - a * b
                if c:
                    v[k] = c
                else:
                    v.pop(k, None)
    return len(piv)


def add_term(d, i, a):
    if a:
        d[i] = d.get(i, 0) + a
        if not d[i]:
            del d[i]


class Tensor:
    def __init__(self, scope, polys):
        self.s = tuple(scope)
        self.polys = polys
        self.one = {(0,) * len(self.s): 1}
        self.basis = list(product(*(range(len(polys[v]) - 1) for v in self.s)))
        self.index = dict(zip(self.basis, range(len(self.basis))))
        self.red = {}
        for v in self.s:
            g = polys[v]
            d = len(g) - 1
            assert g[-1] == 1
            red = [{k: 1} for k in range(d)]
            for k in range(d, 2 * d - 1):
                r = {}
                for j in range(d):
                    for z, c in red[k - d + j].items():
                        add_term(r, z, -g[j] * c)
                red.append(r)
            self.red[v] = red

    def mult(self, p, q):
        out = {}
        for a, av in p.items():
            for b, bv in q.items():
                spans = [tuple(self.red[v][i+j].items())
                         for v, i, j in zip(self.s, a, b)]
                for term in product(*spans):
                    exp = tuple(z for z, _ in term)
                    coeff = av * bv
                    for _, c in term:
                        coeff *= c
                    add_term(out, exp, coeff)
        return out

    def eval(self, poly, elt):
        r = {}
        for c in reversed(poly):
            r = self.mult(r, elt)
            add_term(r, next(iter(self.one)), c)
        return r

    def lift(self, p, src):
        at = {v: i for i, v in enumerate(src)}
        return {tuple(e[at[v]] if v in at else 0 for v in self.s): c
                for e, c in p.items()}

    def row(self, p):
        return {self.index[e]: c for e, c in p.items()}

    def times_basis(self, p):
        return [self.row(self.mult(p, {e: 1})) for e in self.basis]

    def ideal_rows(self, rels):
        return [row for p in rels for row in self.times_basis(p)]


def pmul(f, g):
    r = [0] * (len(f)+len(g)-1)
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            r[i+j] += a*b
    return tuple(r)


def prep(scope, polys, factors):
    ring = Tensor(scope, polys)
    if not scope:
        theta, blocks = {}, [((0, 1), 1)]
    elif len(scope) == 1:
        theta, blocks = {(1,): 1}, factors[scope[0]]
    else:
        # Test scopes below have x0 dual and one split variable x_v^2=1.
        assert scope[0] == 0 and len(scope) == 2
        theta, blocks = {(1, 0): 1, (0, 1): 3}, [((-3, 1), 2), ((3, 1), 2)]
    g = (1,)
    for f, e in blocks:
        for _ in range(e):
            g = pmul(g, f)
    assert len(g)-1 == len(ring.basis) and ring.eval(g, theta) == {}
    powers, a = [], ring.one
    for _ in ring.basis:
        powers.append(ring.row(a))
        a = ring.mult(a, theta)
    assert rank(powers) == len(ring.basis)
    return theta, blocks


def convolve(a, b):
    o = Counter()
    for (f, i), x in a.items():
        for (g, j), y in b.items():
            if f == g:
                o[f, min(i, j)] += x*y
    return o


def dp(polys, factors, bags, parents, rels):
    scopes = [() if p < 0 else tuple(sorted(set(bags[t]) & set(bags[p])))
              for t, p in enumerate(parents)]
    info = {s: prep(s, polys, factors) for s in set(scopes)}
    children = [[] for _ in bags]
    for t, p in enumerate(parents):
        if p >= 0:
            assert p < t
            children[p].append(t)
    messages = {}
    for t in reversed(range(len(bags))):
        A = Tensor(bags[t], polys)
        base = A.ideal_rows(rels[t])
        by_scope = {}
        for c in children[t]:
            s = scopes[c]
            msg = messages[c]
            by_scope[s] = convolve(by_scope[s], msg) if s in by_scope else msg
        out = Counter()
        for select in product(*(m.items() for m in by_scope.values())):
            rows = list(base)
            weight = 1
            for s, ((f, e), m) in zip(by_scope, select):
                weight *= m
                a = A.eval(f, A.lift(info[s][0], s))
                b = A.one
                for _ in range(e):
                    b = A.mult(a, b)
                rows += A.times_basis(b)
            theta, blocks = info[scopes[t]]
            for f, e in blocks:
                a = A.eval(f, A.lift(theta, scopes[t]))
                b = A.one
                k = [0]
                for _ in range(e):
                    b = A.mult(a, b)
                    v = len(A.basis) - rank(rows + A.times_basis(b))
                    assert v % (len(f)-1) == 0
                    k.append(v // (len(f)-1))
                k.append(k[-1])
                for j in range(1, e+1):
                    gap = 2*k[j] - k[j-1] - k[j+1]
                    assert gap >= 0
                    if gap:
                        out[f, j] += weight*gap
        messages[t] = out
    return messages[0][((0, 1), 1)], messages


def brute(polys, bags, rels):
    A = Tensor(tuple(range(len(polys))), polys)
    ideal = []
    for bag, terms in zip(bags, rels):
        ideal += [A.lift(p, bag) for p in terms]
    return len(A.basis) - rank(A.ideal_rows(ideal))


def check(polys, factors, bags, parents, rels, known=None):
    length, messages = dp(polys, factors, bags, parents, rels)
    assert length == brute(polys, bags, rels)
    assert known is None or length == known
    return length, messages


dual = (0, 0, 1), [((0, 1), 2)]
trip = (0, 0, 0, 1), [((0, 1), 3)]
bin01 = (0, -1, 1), [((0, 1), 1), ((-1, 1), 1)]
plusminus = (-1, 0, 1), [((-1, 1), 1), ((1, 1), 1)]
field2 = (-2, 0, 1), [((-2, 0, 1), 1)]
ram2 = (4, 0, -4, 0, 1), [((-2, 0, 1), 2)]
ram3 = (9, 0, -6, 0, 1), [((-3, 0, 1), 2)]

g, f = zip(ram2, ram3, bin01)
known_nonsplit, _ = check(g, f, [(0, 2), (0, 1)], [-1, 0],
    [[{(0, 1): 1}], [{(2, 2): 1, (0, 2): -2, (2, 0): -3, (0, 0): 6}]], 12)
g, f = zip(dual, plusminus, plusminus, bin01, bin01, bin01)
known_groups, messages = check(g, f, [(0,1,2), (0,1,3), (0,1,4), (0,2,5)],
    [-1, 0, 0, 0], [
        [{(1,1,0): 1, (1,0,1): -1}],
        [{(1,0,1): 1, (1,1,0): -1}],
        [{(1,0,0): 1, (1,0,1): -1}],
        [{(1,0,0): 1, (1,1,0): 1, (1,0,1): -2}],
    ])
assert len(messages[1]) > 1
g, f = zip(dual, bin01, field2)
check(g, f, [(0,), (1,), (2,)], [-1, 0, 0], [[{(1,): 1}], [], []], 4)
check(g, f, [(0,), (1,), (2,)], [-1, 0, 0], [[], [{(0,): 1}], []], 0)

rng = Random(20261128)
random_cases = 0
for fixed_tree in ([(0,1), (1,2), (2,3)],
                   [(0,1), (0,2), (0,3)],
                   [(0,), (0,1), (0,2), (0,3)]):
    for _ in range(8):
        g, f = zip(*(rng.choice((dual, trip, bin01, field2)) for _ in range(4)))
        parents = [-1, 0, 1] if fixed_tree[1] == (1,2) else [-1] + [0]*(len(fixed_tree)-1)
        rels = []
        for bag in fixed_tree:
            basis = Tensor(bag, g).basis
            p = {}
            for _ in range(2):
                add_term(p, rng.choice(basis), rng.choice((-2,-1,1,2)))
            rels.append([p] if rng.randrange(4) else [])
        check(g, f, fixed_tree, parents, rels)
        random_cases += 1

n = 200
g, f = zip(*(dual for _ in range(n)))
length, _ = dp(g, f, [(i,i+1) for i in range(n-1)],
    [-1] + list(range(n-2)), [[{(1,1): 1}] for _ in range(n-1)])
a, b = 0, 1
for _ in range(n+2):
    a, b = b, a+b
assert length == a
print("monogenic: 24 random tree comparisons; 4 targeted full tensor comparisons")
print(f"nonsplit degree={known_nonsplit}; multiscope grouped degree={known_groups}")
print(f"200-variable nilpotent path: F_202={length}")
