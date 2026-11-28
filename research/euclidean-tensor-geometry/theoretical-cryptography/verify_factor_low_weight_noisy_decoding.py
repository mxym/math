#!/usr/bin/env python3
"""Exact conditional inner construction, small quantum marginals and readout."""
from collections import Counter
from itertools import combinations, product
from math import comb
from random import Random

if not __debug__:
    raise RuntimeError("Run exact assertions without python -O.")


def mask_indices(number, h):
    return sum(1 << j for j in h)


def low_masks(n, d):
    return [mask_indices(n, h) for w in range(1, d)
            for h in combinations(range(n), w)]


def inner_code(ell, m, d):
    """Use a common denominator 2**m for every conditional expectation."""
    unknown = [(1 << (2*ell)) - 1] * m
    ones = [0] * m
    dual_masks = low_masks(m, d)
    tails = [[sum(comb(n, k) for k in range(max(0, min(n+1, s))))
              for s in range(d+1)] for n in range(m+1)]

    def bad():
        total = 0
        for s in range(1, 1 << (2*ell)):
            known = sum(not (v & s) and bool((a & s).bit_count() & 1)
                        for v, a in zip(unknown, ones))
            if known >= d:
                continue
            r = sum(bool(v & s) for v in unknown)
            total += tails[r][d-known] << (m-r)
        for h in dual_masks:
            ind = [i for i in range(m) if h >> i & 1]
            free = 0
            for a in range(ell):
                u = 1 << a
                if any(unknown[i] & u for i in ind):
                    free += 1
                elif sum(bool(ones[i] & u) for i in ind) & 1:
                    break
            else:
                total += 1 << (m-free)
        return total

    initial = last = bad()
    assert last < 1 << m
    for i,j in product(range(m),range(2*ell)):
        b = 1 << j
        unknown[i] ^= b
        c0 = bad()
        ones[i] ^= b
        c1 = bad()
        assert c0 + c1 == 2 * last
        if c0 <= c1:
            ones[i] ^= b
            last = c0
        else:
            last = c1
    assert last == 0
    assert min(sum((a & v).bit_count() & 1 for a in ones)
               for v in range(1,1 << (2*ell))) >= d
    assert all(any(sum(bool(ones[i] >> a & 1) for i in range(m)
                       if h >> i & 1) & 1 for a in range(ell)) for h in dual_masks)
    return initial


def mul(a,b):
    """GF(4) as GF(2)[X]/(X²+X+1)."""
    g=0
    while b:
        if b & 1:
            g ^= a
        a <<= 1
        if a & 4:
            a ^= 7
        b >>= 1
    return g


def evaluate(poly, x):
    y = 0
    for c in reversed(poly):
        y = mul(y,x) ^ c
    return y


def binary_encode(a, m):
    return (m*15) ^ ((a & 1)*3) ^ ((a >> 1)*5)


def all_words():
    words = []
    for a in range(4):
        ca = []
        for b in range(4):
            f = [b,a]
            symbols = [evaluate(f,z) for z in range(4)]
            for mask in range(16):
                ca.append(sum(binary_encode(y,mask >> i & 1) << (4*i)
                              for i,y in enumerate(symbols)))
        words.append(ca)
    assert all(len(set(w)) == 64 for w in words)
    assert len(set(sum(words, []))) == 256
    return words


def all_marginal_identities():
    words = all_words()
    count = 0
    for size in range(4):
        for position in combinations(range(16),size):
            s = mask_indices(16,position)
            c = ((1 << 16)-1)^s
            # Each computational cross term vanishes after partial trace
            # unless its two words agree on the complement.
            seen = set()
            hist = []
            for u in words:
                dis = {z & c for z in u}
                assert len(dis) == 64 and not (dis & seen)
                seen.update(dis)
                # The reduced unnormalized density is diagonal, with the
                # same count on each diagonal for each logical label.
                hist.append(Counter(z & s for z in u))
            assert all(h == hist[0] for h in hist)
            count += 1
    return count


def xor_all(values):
    s = 0
    for v in values:
        s ^= v
    return s


def steane(which, m):
    g0 = [sum(1 << i for i in range(7) if (i+1) >> j & 1) for j in range(3)]
    return (127 if which else 0) ^ xor_all(g0[j] for j in range(3) if m >> j & 1)


def decoder(y):
    """Small instance of Welch-Berlekamp over GF(4) with k=2,e=1."""
    sols = []
    for A0, B0, B1, B2 in product(range(4),repeat=4):
        a,b = (A0,1),(B0,B1,B2)
        if all(evaluate(b,z) == mul(evaluate(a,z),y[z]) for z in range(4)):
            v2 = B2
            v1 = B1 ^ mul(A0,v2)
            assert B0 == mul(A0,v1)
            sols.append((v1,v2))
    assert sols and len(set(sols)) == 1
    return sols[0]


def readout_replay():
    rng = Random(597593)
    count = 0
    code = [(steane(a,b), a) for a,b in product(range(2),range(8))]
    assert min((u^v).bit_count() for (u,_),(v,__) in combinations(code,2)) == 3
    for const,lead in product(range(4),repeat=2):
        for corrupt in range(4):
            for _ in range(6):
                y = []
                for i in range(4):
                    x = evaluate([const,lead],i)
                    z0,z1 = steane(x & 1,rng.randrange(8)),steane(x >> 1,rng.randrange(8))
                    if i == corrupt:
                        # Completely corrupt a single outer symbol.
                        z0,z1 = rng.randrange(128),rng.randrange(128)
                    else:
                        z0 ^= 1 << rng.randrange(7)
                        z1 ^= 1 << rng.randrange(7)
                    a = min(((u^z0).bit_count(), a) for u,a in code)[1]
                    b = min(((u^z1).bit_count(), b) for u,b in code)[1]
                    y.append(a + 2*b)
                assert decoder(y) == (const,lead)
                count += 1
    return count


def main():
    ci = inner_code(5,20,2)
    checks = all_marginal_identities()
    rs = readout_replay()
    assert ci == 676843 and checks == 697 and rs == 384
    print("PASS", ci, "/ 2^20 initial conditional bad count;", checks,
          "complete logical marginal/coherence checks;", rs, "inner/outer decodes")


if __name__ == "__main__":
    main()
