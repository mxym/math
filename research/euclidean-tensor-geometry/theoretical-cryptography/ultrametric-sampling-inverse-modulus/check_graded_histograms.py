"""Check factorial grading, anchors, sparse cancellation, and table coding."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import factorial, prod

# Raw model: leaves are labelled by consecutive integers.
def node(h, *children):
    return (h, children)


def leaves(t):
    return (t,) if isinstance(t, int) else sum(map(leaves, t[1]), ())


def count_vectors(n, d):
    if n == 1:
        yield (d,)
    else:
        for k in range(d + 1):
            for v in count_vectors(n - 1, d - k):
                yield (k,) + v


def canon(t, counts):
    if isinstance(t, int):
        m = counts.get(t, 0)
        return (0, m) if m else None
    sub = tuple(sorted(k for s in t[1] if (k := canon(s, counts)) is not None))
    if not sub:
        return None
    return sub[0] if len(sub) == 1 else (t[0], sub)


@lru_cache(None)
def degree(p):
    return p[1] if p[0] == 0 else sum(map(degree, p[1]))


@lru_cache(None)
def distinct(p):
    return 1 if p[0] == 0 else sum(map(distinct, p[1]))


def hist(t, ws, limit):
    if t is None:
        return {}
    ls = leaves(t)
    out = defaultdict(F)
    for d in range(1, limit + 1):
        for v in count_vectors(len(ls), d):
            c = dict(zip(ls, v))
            p = canon(t, c)
            mass = factorial(d) * prod(ws[a]**c[a] / factorial(c[a]) for a in ls)
            out[p] += mass
    return dict(out)


def assemble(h, m):
    if len(m) == 1:
        return m[0]
    return h, m


def split(h, p):
    return p[1] if p[0] == h else (p,)


def dictionary(h, H):
    return {(): F(1)} | {split(h,p): x/factorial(degree(p)) for p,x in H.items()}


def row_product(children, ws, cap):
    result = {(): F(1)}
    for child in children:
        out = defaultdict(F, result)
        for p, x in hist(child, ws, cap).items():
            for m, y in result.items():
                key = tuple(sorted(m + (p,)))
                if sum(map(degree, key)) <= cap:
                    out[key] += x*y/factorial(degree(p))
        result = dict(out)
    return result


def mark_top(C, pred, count):
    marked = defaultdict(F)
    for m, x in C.items():
        if sum(map(pred, m)) == count:
            marked[tuple(p for p in m if not pred(p))] += x
    const = marked[()]
    assert const > 0
    return {m: x/const for m, x in marked.items()}, const


def divide(C, A):
    U = {(): F(1)}
    for term in sorted((m for m in C if m), key=lambda m: sum(map(degree,m))):
        value = C[term]
        for a, coeff in A.items():
            if not a or Counter(a) - Counter(term):
                continue
            rest = tuple(sorted((Counter(term) - Counter(a)).elements()))
            value -= coeff * U.get(rest, 0)
        assert value >= 0
        if value:
            U[term] = value
    return U


def padding(p, extra):
    def best(q):
        return q[1] if q[0] == 0 else max(map(best, q[1]))
    if p[0] == 0:
        return (0, p[1]+extra)
    a = list(p[1])
    j = max(range(len(a)), key=lambda i: best(a[i]))
    a[j] = padding(a[j], extra)
    return p[0], tuple(sorted(a))


panels = [
    node(4, 0, node(2,1,2)),
    node(4, node(1,0,1), node(2,2,3), 4),
    node(4, node(1,0,1), node(1,2,3), 4),
    node(5, node(4,0,node(1,1,2)), node(4,3,node(2,4,5)), 6),
    node(6, node(5,node(4,0,1),2,3), node(3,4,5), 6),
    node(6, node(3,0,1), node(2,2,3), node(1,4,5), 6),
    node(6, node(2,0,1,2), node(2,3,4,5), node(1,6,7)),
]
ct = Counter()
for t in panels:
    h, kids = t
    sizes = [len(leaves(k)) for k in kids]
    n, M = sum(sizes), max(sizes)
    big = [k for k in kids if len(leaves(k)) == M]
    small = [k for k in kids if len(leaves(k)) < M]
    c, s = len(big), n - len(big)*M
    for trial in range(5):
        raw = [1+((j+2)**2 * (trial+3) + j*trial) % 29 for j in range(n)]
        ws = tuple(F(a,sum(raw)) for a in raw)
        H = hist(t, ws, n)
        C = dictionary(h, H)
        assert C == row_product(kids, ws, n)
        assert len({assemble(h,m) for m in C if m}) == len(H)
        U, a = mark_top(C, lambda p: degree(p)==M and distinct(p)==M, c)
        assert a == prod(ws[j] for k in big for j in leaves(k))
        assert U == row_product(small, ws, s)
        B = divide(C, row_product(small, ws, n))
        assert B == row_product(big, ws, n)
        full = {m:x for m,x in B.items() if all(degree(p)<=M for p in m)}
        assert full == {m:x for m,x in row_product(big,ws,M*c).items()
                        if all(degree(p)<=M for p in m)}
        groups = defaultdict(list)
        for k in big:
            groups[canon(k,{j:1 for j in leaves(k)})].append(k)
        for pattern, copies in groups.items():
            Q, a_theta = mark_top(full, lambda p: degree(p)==M and
                                 distinct(p)==M and p!=pattern, c-len(copies))
            true = {m:x for m,x in row_product(copies,ws,M*len(copies)).items()
                    if all(degree(p)<=M for p in m)}
            assert Q == true
            assert a_theta == prod(ws[j] for k in big if k not in copies for j in leaves(k))
            ct['type_products'] += 1
        # Compare specialization of the full sparse dictionary to computed leaf factors.
        variables = sorted({p for m in full for p in m})
        base = factorial(M)*sum(raw)**M + 1
        scale = base-1
        power = {p:base**i for i,p in enumerate(variables)}
        result = defaultdict(F)
        roots = []
        for m,x in full.items():
            result[len(m)] += x*prod(power[p] for p in m)
        expected = [F(1)]
        for k in big:
            row = {p: x/factorial(degree(p)) for p,x in hist(k,ws,M).items()}
            slope = sum(row.get(p,0)*power[p] for p in variables)
            digits = scale*slope
            assert digits.denominator==1
            digits = digits.numerator
            for p in variables:
                digits, digit = divmod(digits, base)
                assert F(digit,scale) == row.get(p,0)
            assert digits==0
            nxt = expected + [F(0)]
            for j,x in enumerate(expected):
                nxt[j+1] += slope*x
            expected = nxt
            roots.append(slope)
        assert expected == [result[j] for j in range(c+1)]
        top = {p for p in H if degree(p)==n}
        for j in range(1,n):
            source = {p for p in H if degree(p)==j}
            dst = {padding(p,n-j) for p in source}
            assert len(dst) == len(source) and dst <= top
            ct['padding'] += len(dst)
        ct['rows'] += len(H)
        ct['panels'] += 1
        ct['digits'] += len(variables)*len(roots)

print('Graded table panels / exact rows / shape-marker products:',ct['panels'],
      ct['rows'],ct['type_products'])
print('Padding injections / recovered exact encoded digits:',ct['padding'],ct['digits'])
