#!/usr/bin/env python3
"""Exact replay for the many-outcome postselection result; standard library."""
from itertools import product
from random import Random
from verify_factor_ordered_pauli_commuting_dilation import (
    combine, comm, commuting_heis, heis, parity, rank_factor, word,
)


def linear_image(gs):
    span = {0}
    for g in gs:
        span |= {g ^ s for s in span}
    return span


def selector_image(axis, cs):
    return {u: sum(comm((0,c,0), p) << j for j,p in enumerate(axis))
            for u,c in enumerate(cs)}


def amp_action(p, vec):
    """Apply i^k X^x Z^z to a Gaussian-integer column vector."""
    x, z, k = p
    new = [(0,0)] * len(vec)
    for v, (a,b) in enumerate(vec):
        q = (k + 2*parity(v & z)) % 4
        new[v ^ x] = ((a,b),(-b,a),(-a,-b),(b,-a))[q]
    return new


def dot_gint(a, b):
    return (sum(x*z+y*w for (x,y),(z,w) in zip(a,b)),
            sum(x*w-y*z for (x,y),(z,w) in zip(a,b)))


def test_fourier(qs, vec, rows, rng):
    m = len(qs)
    words = [word(qs, a) for a in range(1 << m)]
    ws = [amp_action(w, vec) for w in words]
    dim = len(vec)
    norm, zero = dot_gint(vec, vec)
    assert norm > 0 and zero == 0
    orthog = [t for t in range(1 << m) if all(not parity(row&t) for row in rows)]
    rspace = linear_image(rows)
    weight = []
    for b in range(1 << m):
        sq = 0
        for i,k in product(range(dim), (0,1)):
            cell = sum((1-2*parity(a&b))*w[i][k] for a,w in enumerate(ws))
            sq += cell*cell
        weight.append(sq)
        # Two different evaluations of |F(b)|^2, scaled by 2^(2m)*||vec||^2.
        small = dot_gint(vec, [tuple(sum((1-2*parity(b&t))*ws[t][i][k]
                                          for t in orthog) for k in (0,1))
                              for i in range(dim)])
        assert small[1] == 0 and sq == (1 << m)*small[0]
    assert sum(weight) == norm * (1 << (2*m))
    for b in range(1 << m):
        assert all(weight[b] == weight[b ^ s] for s in rspace)
    target = rng.sample(range(1 << m), k=rng.randint(0,1 << m))
    bound = max(sum((b ^ s) in target for s in rspace) for b in range(1 << m))
    den = norm * (1 << (2*m))
    assert len(rspace)*sum(weight[b] for b in target) <= den*bound
    return len(rspace)


def test_readout(n, ps, ts, out, rng):
    rows, _, X, Z, r = rank_factor(ps)
    m = len(ps)
    ext = [combine(p,q,n) for p,q in zip(ps,zip(X,Z,[0]*m))]
    rv = [sum(parity(v & x) << j for j,x in enumerate(X)) for v in range(1 << r)]
    t = selector_image(ps, range(1 << n))
    inv = {}
    for c,b in t.items():
        inv.setdefault(b,c)
    K = [v for v,b in enumerate(rv) if b in inv]
    H = [a for a in range(1 << r) if all(not parity(a & v) for v in K)]
    assert len(K)*len(H) == (1 << r)
    assert len(set(rv)) == (1 << r)
    assert len(K) == len(linear_image(rows) & set(inv))
    phase = {}
    for v in K:
        phase[v] = parity(inv[rv[v]] & out[0])
    src = heis(ps, ts, out)
    if any(phase[v ^ w] != phase[v] ^ phase[w] for v,w in product(K, repeat=2)):
        # Multiple lifts of a syndrome differ by a central input stabilizer.
        assert any(b == 0 and parity(c & out[0]) for c,b in t.items())
        assert src == (0,0)
        return 0, 0, 0
    w = next(a for a in range(1 << r) if all(parity(a&v) == phase[v] for v in K))
    candidates = {a ^ w for a in H}
    sum_a = sum_b = 0
    for a in range(1 << r):
        val = commuting_heis(ext, ts, combine(out,(a,0,0),n))
        if a in candidates:
            sum_a += val[0]
            sum_b += val[1]
        else:
            assert val == (0,0)
    assert src == (sum_a,sum_b)
    for v in K:
        signs = [(t*(1-2*((rv[v]>>j)&1)))%8 for j,t in enumerate(ts)]
        e = 1-2*phase[v]
        assert heis(ps, signs, out) == (e*src[0],e*src[1])
    return len(K),len(H),int(src != (0,0))


def main():
    rng = Random(229)
    cases = replays = nzero = largest_shrink = 0
    for n in (1,2,3):
        axes = [(x,z,parity(x&z)+k)
                for x,z,k in product(range(1<<n),range(1<<n),(0,2))]
        for m in range(7):
            for _ in range(10):
                ps = rng.choices(axes,k=m)
                rows = [sum(comm(p,q)<<j for j,q in enumerate(ps[:i]))
                        for i,p in enumerate(ps)]
                vec = [(rng.randint(-2,2),rng.randint(-2,2)) for i in range(1<<n)]
                if not any(x or y for x,y in vec):
                    vec[0] = (1,0)
                test_fourier(ps,vec,rows,rng)
                cases += 1
                a,b,z = test_readout(n,ps,rng.choices((1,3,5,7),k=m),rng.choice(axes),rng)
                replays += 1
                largest_shrink=max(a,largest_shrink)
                nzero += z
    n=5
    ps=[(1<<j,0,0) for j in range(n)] + [(0,3<<j,0) for j in range(n-1)] + [(0,1<<(n-1),0)]
    assert test_readout(n,ps,[1]*(2*n),(0,1,0),rng) == (32,1,1)
    print("PASS: %d exact Fourier orbit tests, %d exact output replays (%d nonzero),"
          " maximum random saving factor %d, explicit 32-to-1 readout"
          %(cases,replays,nzero,largest_shrink))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("run in normal Python mode, without -O")
    main()
