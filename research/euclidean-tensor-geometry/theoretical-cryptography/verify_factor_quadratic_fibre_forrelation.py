#!/usr/bin/env python3
"""Exact small checks for the quadratic-fibre Forrelation identity (no packages)."""
from itertools import product
from random import Random

if not __debug__:
    raise RuntimeError("Run the exact checks without python -O.")


def parity(z):
    return z.bit_count() & 1


def dot(x, y):
    return parity(x & y)


def sign(bit):
    return 1 - 2 * bit


def anf(terms, z):
    return sum((i & z) == i for i in terms) & 1


def pack(bits):
    return sum((x & 1) << i for i, x in enumerate(bits))


def mat(rows, x):
    return pack(dot(row, x) for row in rows)


def transform(rows, w):
    out = 0
    for i, row in enumerate(rows):
        if (w >> i) & 1:
            out ^= row
    return out


def normal_walsh(t, q):
    """Independent normal-form spectrum in the original coordinate system."""
    c = q(0)

    def polar(x, y):
        return q(x ^ y) ^ q(x) ^ q(y) ^ c

    basis = [1 << i for i in range(t)]
    pairs = []
    while (pair := next(((i, j) for i in range(len(basis))
                         for j in range(i + 1, len(basis))
                         if polar(basis[i], basis[j])), None)) is not None:
        i, j = pair
        e, f = basis[i], basis[j]
        pairs.append((e, f))
        basis = [z ^ (e if polar(z, f) else 0) ^ (f if polar(z, e) else 0)
                 for k, z in enumerate(basis) if k != i and k != j]
    syndromes = {}
    for w in range(1 << t):
        if any(dot(w, z) != (q(z) ^ c) for z in basis):
            continue
        bit = c
        for e, f in pairs:
            bit ^= (q(e) ^ c ^ dot(w, e)) & (q(f) ^ c ^ dot(w, f))
        syndromes[w] = bit
    rank = 2 * len(pairs)
    assert len(syndromes) == 1 << rank
    if syndromes:
        w0 = next(iter(syndromes))
        # A translated support is a vector space (tiny t only).
        support = {w ^ w0 for w in syndromes}
        assert all(x ^ y in support for x in support for y in support)
    return rank, syndromes


def check(a, b, t, F, h, pi, M, nu, q, required_rank=None):
    rank, nw = normal_walsh(t, q)
    if required_rank is not None:
        assert rank == required_rank
    for w in range(1 << t):
        direct = sum(sign(q(z) ^ dot(w, z)) for z in range(1 << t))
        expect = sign(nw[w]) << (t - rank // 2) if w in nw else 0
        assert direct == expect
    direct_num = 0
    reduced_signed = 0
    fs = {(u, v): F(u, v) for u, v in product(range(1 << a), range(1 << b))}
    images = []
    for y in range(1 << b):
        hy, py, my, ny = h(y), pi(y), M(y), nu(y)
        assert 0 <= py < (1 << a) and len(my) == t
        assert all(0 <= row < (1 << a) for row in my)
        assert 0 <= ny < (1 << t)
        gs = [hy ^ dot(x, py) ^ q(mat(my, x) ^ ny) for x in range(1 << a)]
        for x, gx in enumerate(gs):
            direct_num += sum(sign(fuv ^ gx ^ dot(x, u) ^ dot(y, v))
                              for (u, v), fuv in fs.items())
        images.append(len({transform(my, w) for w in nw}))
        for w, qw in nw.items():
            u = py ^ transform(my, w)
            reduced_signed += sum(sign(fs[u, v] ^ hy ^ qw ^ dot(w, ny) ^ dot(y, v))
                                  for v in range(1 << b))
    # direct_num = 2^(a-rank/2)*reduced_signed, even when the exponent is negative.
    assert (direct_num << (rank // 2)) == reduced_signed << a
    assert direct_num ** 2 <= 1 << (3 * (a + b))
    assert (b - a + rank != 0 or
            direct_num ** 2 * (1 << (2 * (2 * b + rank))) ==
            reduced_signed ** 2 * (1 << (3 * (a + b))))
    return rank, tuple(images), direct_num, reduced_signed


def random_anf(rng, n, max_degree):
    return [i for i in range(1 << n) if i.bit_count() <= max_degree and rng.randrange(3) == 0]


def random_pack(rng, outputs, b, d):
    coefficients = [random_anf(rng, b, d) for _ in range(outputs)]
    return lambda y: pack(anf(p, y) for p in coefficients)


def main():
    rng = Random(221823)
    identities = 0
    ranks_seen = set()
    odd_normalizations = 0
    collisions = 0
    for a, b, t in product(range(4), range(3), range(6)):
        f = random_anf(rng, a + b, 3)
        h, q = random_anf(rng, b, 2), random_anf(rng, t, 2)
        pi, nu = random_pack(rng, a, b, 2), random_pack(rng, t, b, 2)
        rows = [random_pack(rng, a, b, 2) for _ in range(t)]
        F = lambda u, v: anf(f, u | v << a)
        r, images, _, _ = check(a, b, t, F, lambda y: anf(h, y), pi,
                                  lambda y: [row(y) for row in rows], nu,
                                  lambda z: anf(q, z))
        ranks_seen.add(r)
        odd_normalizations += (b - a + r) & 1
        collisions += min(images) < (1 << r)
        identities += 1

    # Structured nonlocal cubic F, non-Clifford G and (second run) variable-rank M.
    var_rank = 0
    for k in (1, 2):
        a, b, t = 3 * k, k, 2 * k
        qterms = [3 << (2 * j) for j in range(k)]
        F = lambda u, v: (sum(dot(u, 1 << i) *
                               dot(u, 1 << ((i+1) % a)) *
                               dot(v, 1 << (i % b))
                               for i in range(a)) & 1)
        for drops in (False, True):
            def M(y):
                for j in range(k):
                    yield ((0 if drops else 1 << (2*j)) ^
                           ((1 << (2*k+j)) if y >> j & 1 else 0))
                    yield 1 << (2*j+1)

            r, images, _, _ = check(a, b, t, F, lambda y: 0, lambda y: 0,
                                      lambda y: list(M(y)), lambda y: 0,
                                      lambda z: anf(qterms, z), t)
            assert (b - a + r == 0 and max(images) == (1 << r))
            if drops:
                assert len(set(images)) > 1
                var_rank += 1

    # All Boolean B on zero, one, or two bits, not only one gap sign.
    embedding_cases = 0
    for m in range(3):
        for truth in range(1 << (1 << m)):
            def B(u):
                return (truth >> u) & 1

            r, _, original, reduced = check(
                m, m, 0, lambda u, v: B(u) ^ dot(u, v),
                lambda y: 0, lambda y: y, lambda y: [], lambda y: 0,
                lambda z: 0, 0)
            target = sum(sign(B(u)) for u in range(1 << m))
            # Phi = target / 2^m, and the raw sum has denominator 2^(3m).
            assert original == target << (2 * m)
            assert reduced == target << m and r == 0
            embedding_cases += 1
    assert ranks_seen == {0, 2, 4}
    assert collisions > 0 and odd_normalizations > 0
    assert identities == 72 and embedding_cases == 22 and var_rank == 2
    print("PASS", identities, "random identities;", odd_normalizations,
          "odd normalizations;", collisions, "colliding fibre cases;",
          var_rank, "variable-rank families;", embedding_cases, "BPP embeddings")


if __name__ == "__main__":
    main()
