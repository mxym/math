#!/usr/bin/env python3
"""Finite checks of digit monomials, streamed evaluations, and the address gap."""
from collections import defaultdict
from itertools import product
from random import Random

P = 998244353


def lag(j, x, w):
    ans = 1
    for i in range(w * w):
        if i != j:
            ans = ans * (x - i) * pow((j - i) % P, -1, P) % P
    return ans


def coord_by_sum(bits, ys, w, n):
    acc = 0
    for js in product(range(w*w), repeat=len(bits)):
        term = 1
        for i, (b, j) in enumerate(zip(bits, js)):
            x = pow(3, j, P) * ys[i] % P
            if b:
                x = pow(x, (1 << i) * n * w * w, P)
            term = term * (x if i == 0 else lag(js[i-1], x, w)) % P
        acc = (acc + term * lag(js[-1], ys[-1], w)) % P
    return acc


def coord_by_interpolation(bits, ys, w, n):
    # Independently start from G_empty(z)=z and successively interpolate
    # the polynomial functions in the next dummy argument.
    funcs = lambda z: z
    for i, b in enumerate(bits):
        samples = [funcs(pow(pow(3, j, P) * ys[i] % P,
                    (1 << i) * n * w * w if b else 1, P)) for j in range(w*w)]
        funcs = lambda z, values=tuple(samples): sum(values[j]*lag(j, z, w)
                                                          for j in range(w*w)) % P
    return funcs(ys[-1])


def dot(a, b, p):
    return sum(x * y for x, y in zip(a, b)) % p


def times(row, m, p):
    return [dot(row, col, p) for col in zip(*m)]


def evaluate_entry(ms, a, b, l, r, p):
    if r-l == 1:
        return ms[l][a][b]
    k = (l+r)//2
    return sum(evaluate_entry(ms, a, i, l, k, p) * evaluate_entry(ms, i, b, k, r, p)
               for i in range(len(ms[0]))) % p


def test_abp(seed):
    rng = Random(seed)
    words = panels = seeds = 0
    for p in (2, 3, 7, 113):
        for d in (1, 2, 3, 4):
            for _ in range(9):
                mats = [[[int(i == j) for j in range(d)] for i in range(d)]]
                mats += [[[rng.randrange(p) for _ in range(d)] for _ in range(d)] for _ in range(3)]
                a, b = [rng.randrange(p) for _ in range(d)], [rng.randrange(p) for _ in range(d)]
                coefficients = {}
                for exps in product(range(len(mats)), repeat=4):
                    v = a
                    for e in exps:
                        v = times(v, mats[e], p)
                    coefficients[exps] = dot(v, b, p)
                    words += 1
                for _ in range(4):
                    xs = [rng.randrange(p) for _ in range(4)]
                    direct = sum(c * prod(pow(x, e, p) for x, e in zip(xs, exps))
                                 for exps, c in coefficients.items()) % p
                    ms = [[[sum(pow(x, sigma, p)*mats[sigma][i][j]
                                for sigma in range(len(mats))) % p
                            for j in range(d)] for i in range(d)] for x in xs]
                    joined = sum(a[i]*b[j]*evaluate_entry(ms, i,j,0,4,p)
                                 for i in range(d) for j in range(d)) % p
                    assert direct == joined
                    seeds += 1
                panels += 1
    return panels, words, seeds


def prod(vs):
    val = 1
    for x in vs:
        val *= x
    return val


def test_bound(seed):
    rng = Random(seed)
    nrows = positives = 0
    # Direct increasing-degree recursion in a homogeneous small source
    # whose degree-zero entries are explicitly valid.
    for b in (2, 3, 5):
        for dim in (1, 2, 3):
            for _ in range(18):
                p = rng.choice([2, 3, 7])
                h = rng.randrange(1, 5)
                H = dim * h * b**dim // (b-1)
                constants = [rng.randrange(p) for _ in range(dim)]
                terms = [defaultdict(int) for _ in range(dim)]
                if rng.randrange(2):
                    for i in range(dim):
                        terms[i][i,0] = 1
                else:
                    constants = [0]*dim
                g = [{i: rng.randrange(p) for i in range(1, h+1)} for _ in range(dim)]
                # To use the homogeneous dimension dim in its true bound,
                # add one retained constant coordinate only when forcing is used.
                if rng.randrange(2):
                    g = [{} for _ in range(dim)]
                else:
                    H = (dim+1) * h * b**(dim+1) // (b-1)
                for i in range(dim):
                    for _ in range(4):
                        j, s = rng.randrange(dim), rng.randrange(1,h+1)
                        terms[i][j,s] = rng.randrange(p)
                sensors = {(rng.randrange(dim), rng.randrange(h+1)): rng.randrange(p) for _ in range(6)}
                F = [[c] + [0]*(2*H) for c in constants]
                for i in range(1, 2*H+1):
                    for q in range(dim):
                        F[q][i] = (g[q].get(i,0) + sum(w*F[j][(i-s)//b]
                                   for (j,s),w in terms[q].items() if (i-s)%b == 0 and s <= i))%p
                witness = next((i for i in range(2*H+1) if sum(w*F[j][i-s] for (j,s),w in sensors.items()
                                                               if i>=s)%p), None)
                assert witness is None or witness <= H
                nrows += 1
                positives += witness is not None
    return nrows, positives


def main():
    assert all(pow(3, (P-1)//q, P) != 1 for q in (2,7,17))
    rng = Random(348271)
    coords = 0
    for u in (1,2,3):
        for _ in range(8):
            y = [rng.randrange(P) for _ in range(u+1)]
            for b in product((0,1), repeat=u):
                assert coord_by_sum(b, y, 2, 4) == coord_by_interpolation(b, y, 2, 4)
                coords += 1
    # Two distinct paths on the same digit are visible. If summed over
    # the two accepting copies before testing they cancel in F_2.
    a, v = (1,0,0), (0,1,1)
    e = ((0,1,0),(0,0,0),(0,0,0))
    f = ((0,0,1),(0,0,0),(0,0,0))
    assert dot(times(a,e,2),v,2) == dot(times(a,f,2),v,2) == 1
    assert dot([0,1,1],v,2) == 0
    print("Generator coordinates / matrix cases, monomials, evaluated seeds / NFA duplicate check:",
          coords, *test_abp(84511), 1)
    seen = 0
    for e in range(1, 10):
        m, k = 3**e, 3**(e-1)
        p = 1
        for j in range(2*k):
            assert (p == m-1) == (j == k)
            p = 2*p % m
            seen += 1
        assert p == 1
        assert ((1 << k)-(m-1)) % m == 0
    print("Unmasked small systems / nonzero in replay window / modular address terms:",
          *test_bound(79934), seen)


if __name__ == "__main__":
    main()
