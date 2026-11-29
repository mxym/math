#!/usr/bin/env python3
"""Exact affine-Gauss, collision and prefix-energy checks for stable phase fibers."""
from fractions import Fraction as F
from itertools import combinations
from random import Random

if not __debug__:
    raise RuntimeError("Run without -O")

O, I = (F(0), F(0)), (F(1), F(0))
PHASE = (I, (F(0), F(1)), (F(-1), F(0)), (F(0), F(-1)))


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def mul(x, y):
    return x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0]


def scale(a, x):
    return a*x[0], a*x[1]


def con(x):
    return x[0], -x[1]


def sq(x):
    return x[0]**2+x[1]**2


def total(xs):
    out = O
    for x in xs:
        out = add(out, x)
    return out


def parity(mask):
    return mask.bit_count() & 1


def rhs(eq, x):
    return all(parity(mask & x) == b for mask, b in eq)


def affine_slice(n, eq):
    piv = {}
    for mask, b in eq:
        while mask:
            i = (mask & -mask).bit_length()-1
            if i not in piv:
                piv[i] = mask, b
                break
            row, v = piv[i]
            mask, b = mask^row, b^v
        else:
            if b:
                return None
    free = [i for i in range(n) if i not in piv]

    def solve(x, adj):
        for i in sorted(piv, reverse=True):
            m, b = piv[i]
            if parity(x & m) ^ (adj*b):
                x ^= 1 << i
        return x

    return solve(0, 1), tuple(solve(1 << i, 0) for i in free)


def aff(x, a, dirs):
    for i, d in enumerate(dirs):
        if x >> i & 1:
            a ^= d
    return a


def fit(n, f):
    c = f(0) % 4
    q = {0: c}
    for i in range(n):
        b = 1 << i
        q[b] = (f(b)-c) % 4
    for i, j in combinations(range(n), 2):
        a, b = 1 << i, 1 << j
        q[a | b] = (f(a | b)-q[a]-q[b]-c) % 4
        assert q[a | b] in (0, 2)
    return {k: v for k, v in q.items() if v}


def qeval(q, x):
    return sum(v for k, v in q.items() if x & k == k) % 4


def gauss(n, q, eq=()):
    """Unnormalized sum over the affine restriction, by last-variable recursion."""
    if eq:
        ans = affine_slice(n, eq)
        if ans is None:
            return O
        off, dirs = ans
        return gauss(len(dirs), fit(len(dirs), lambda x: qeval(q, aff(x, off, dirs))))
    if n == 0:
        return PHASE[q.get(0, 0)]
    bit = 1 << (n-1)
    a = q.get(bit, 0)
    low = {k: v for k, v in q.items() if not k & bit}
    lin = 0
    for i in range(n-1):
        if q.get(bit | (1 << i), 0):
            lin |= 1 << i
    if a % 2 == 0:
        return scale(2, gauss(n-1, low, ((lin, a//2),)))
    shifted = fit(n-1, lambda x: qeval(low, x)-a*parity(lin & x))
    return mul(add(I, PHASE[a]), gauss(n-1, shifted))


def pull(terms, a, dirs):
    out = []
    for c, q, eq in terms:
        qn = fit(len(dirs), lambda x: qeval(q, aff(x, a, dirs)))
        eqn = tuple((sum((parity(d & m) << i) for i, d in enumerate(dirs)),
                     v ^ parity(m & a)) for m, v in eq)
        out.append((c, qn, eqn))
    return out


def conj(terms):
    return [(con(c), {k: (-v) % 4 for k, v in q.items()}, eq)
            for c, q, eq in terms]


def product(A, B):
    out = []
    for c, q, eq in A:
        for d, s, es in B:
            p = {k: (q.get(k, 0)+s.get(k, 0)) % 4 for k in q.keys() | s.keys()}
            out.append((mul(c, d), p, eq+es))
    return out


def average(n, terms, extra=()):
    return scale(F(1, 1 << n),
                 total(mul(c, gauss(n, q, eq+extra)) for c, q, eq in terms))


def eval_terms(terms, x):
    return total(mul(c, PHASE[qeval(q,x)]) for c, q, eq in terms if rhs(eq, x))


def rgphase(n, rng):
    q = {0: rng.randrange(4)}
    q.update((1 << j, rng.randrange(4)) for j in range(n))
    q.update(((1 << i) | (1 << j), 2*rng.randrange(2))
             for i, j in combinations(range(n),2))
    return q


def rgpiece(n, rng):
    return ((F(rng.randrange(-3, 4), 4), F(rng.randrange(-3, 4), 4)),
            rgphase(n,rng),
            tuple((rng.randrange(1 << n), rng.randrange(2))
                  for _ in range(rng.randrange(3))))


def test_gauss(rng):
    cnt = 0
    for n in range(10):
        for _ in range(20):
            _, q, eq = rgpiece(n, rng)
            got = gauss(n, q, eq)
            brute = total(PHASE[qeval(q, x)] for x in range(1 << n) if rhs(eq,x))
            assert got == brute
            cnt += 1
    return cnt


def test_collisions(rng):
    cnt = 0
    for n in (2, 3, 4):
        for case in range(8):
            terms = [rgpiece(n,rng) for _ in range(2)]
            if case in (0,1):
                p = rgphase(n,rng)
                huge = F(1 << (120+case*n))
                terms += [((huge, F(0)), p, ()), ((-huge,F(0)), p, ((0,0),))]
            at = rng.randrange(n+1)
            xs = [1 << j for j in range(at, n)]
            us = [1 << j for j in range(n) if rng.randrange(3)==0]
            vs = [1 << j for j in range(n) if rng.randrange(3)==0]
            a, b = rng.randrange(1 << n), rng.randrange(1 << n)
            ds = tuple(xs+us+[0]*len(vs))
            es = tuple(xs+[0]*len(us)+vs)
            u, v = pull(terms,a,ds), pull(terms,b,es)
            m = len(ds)
            got=average(m,product(product(u,conj(u)),product(v,conj(v))))
            brute = F(1,1 << m)*sum(sq(eval_terms(terms,aff(x,a,ds))) *
                                     sq(eval_terms(terms,aff(x,b,es))) for x in range(1 << m))
            assert got == (brute,F(0))
            cnt += 1
    return cnt


def test_fibers(rng):
    cnt = 0
    pruned_leaves = 0
    for n in (2,3,4,5):
        for _ in range(6):
            terms = [rgpiece(n,rng) for _ in range(3)]
            m = rng.randrange(2, 6)
            masks = [rng.randrange(1 << n) for j in range(m)]
            offset = [rng.randrange(2) for j in range(m)]
            vals = [O]*(1 << m)
            for x in range(1 << n):
                k = sum((parity(x & mask)^a) << j
                        for j,(mask,a) in enumerate(zip(masks,offset)))
                vals[k] = add(vals[k], scale(F(1,1 << n),eval_terms(terms,x)))
            orig = tuple(1 << j for j in range(n))
            pair = product(pull(terms,0,orig+(0,)*n),conj(pull(terms,0,(0,)*n+orig)))
            rel = tuple((a | a << n,0) for a in masks)
            for dep in range(m+1):
                for pre in range(1 << dep):
                    pref = tuple((masks[j], (pre >> j & 1)^offset[j]) for j in range(dep))
                    E = average(2*n,pair,rel+pref)
                    want = sum(sq(y) for h,y in enumerate(vals) if h & ((1 << dep)-1)==pre)
                    assert E == (want,F(0))
                    cnt += 1
            # The simultaneous base prune threshold, with a valid exact B.
            B = 3
            cutoff = F(1,16*B)
            curr = [0]
            for dep in range(m+1):
                surviving = []
                for pre in curr:
                    pref = tuple((masks[j], (pre >> j & 1)^offset[j]) for j in range(dep))
                    E,_ = average(2*n,pair,rel+pref)
                    if E >= cutoff**2:
                        surviving.append(pre)
                if dep == m:
                    curr = surviving
                else:
                    curr = [p | b << dep for p in surviving for b in (0,1)]
            missing = set(range(1 << m))-set(curr)
            pruned_leaves += len(missing)
            assert all(sq(vals[i]) < cutoff**2 for i in missing)
            assert sum(sq(vals[i]) for i in missing) <= B*cutoff
    return cnt, pruned_leaves


def test_projection():
    n = 4
    a = [(I,{},())]
    b = [(I,{1:2},((2,0),(4,0)))]
    g00 = average(n,product(conj(a),a))[0]
    g01 = average(n,product(conj(a),b))[0]
    q1 = b+[(scale(-g01/g00,I),{},())]
    gqq = average(n,product(conj(q1),q1))[0]
    assert average(n,product(conj(a),q1)) == O and gqq > 0
    y = [PHASE[2*((x & 7) == 7)^2*((x & 14) == 14)] for x in range(1<<n)]
    ar = [eval_terms(a,x) for x in range(1<<n)]
    br = [eval_terms(b,x) for x in range(1<<n)]
    qr = [eval_terms(q1,x) for x in range(1<<n)]

    def dot(x,y):
        return scale(F(1,1<<n),total(mul(con(u),v) for u,v in zip(x,y)))

    d0, d1 = dot(ar,y), dot(qr,y)
    yhat = [add(mul(scale(1/g00,d0),u),mul(scale(1/gqq,d1),v)) for u,v in zip(ar,qr)]
    residual = [add(u,scale(-1,v)) for u,v in zip(y,yhat)]
    assert dot(ar,residual) == dot(br,residual) == O
    assert dot(yhat,yhat)[0] == sq(d0)/g00+sq(d1)/gqq


def main():
    rng = Random(241001)
    a = test_gauss(rng)
    b = test_collisions(rng)
    c, d = test_fibers(rng)
    test_projection()
    print("PASS gauss=%d collisions=%d prefix_energies=%d pruned_leaves=%d projection=1"
          % (a,b,c,d))


if __name__ == "__main__":
    main()
