#!/usr/bin/env python3
"""Exact small replays for guarded principal witnesses and the graph reduction."""
from itertools import combinations, combinations_with_replacement, product
from random import Random

if not __debug__:
    raise RuntimeError("run the checks without -O")


def coords(x):
    while x:
        i = (x & -x).bit_length() - 1
        yield i
        x &= x - 1


def dot(x, y):
    return (x & y).bit_count() % 2


def mv(rows, x):
    return sum(dot(r, x) << i for i, r in enumerate(rows))


def rank(rows):
    p = {}
    for x in rows:
        while x:
            i = x.bit_length()
            if i not in p:
                p[i] = x
                break
            x ^= p[i]
    return len(p)


def outer(u, w, n):
    return tuple(w if u >> j & 1 else 0 for j in range(n))


def add(a, b):
    return tuple(x ^ y for x, y in zip(a, b))


def updates(A, C, u, v, z):
    n, k = len(A), len(C)
    for j in coords(z):
        A = add(A, outer(u[j], u[j], n))
        C = add(C, outer(v[j], u[j], k))
    return A, C


def symmetric(n, x):
    A = [0] * n
    for b, (i, j) in enumerate(combinations_with_replacement(range(n), 2)):
        if x >> b & 1:
            A[i] |= 1 << j
            A[j] |= 1 << i
    return tuple(A)


def inverse(A):
    n = len(A)
    w = [r | (1 << (n + i)) for i, r in enumerate(A)]
    for c in range(n):
        j = next(j for j in range(c, n) if w[j] >> c & 1)
        w[c], w[j] = w[j], w[c]
        for j in range(n):
            if j != c and w[j] >> c & 1:
                w[j] ^= w[c]
    return tuple(r >> n for r in w)


def principal_bad(H, E, s):
    return any(mv(E, z) == 0 and (mv(H, z) & s) == 0
               for z in range(1, 1 << len(H)) if z & ~s == 0)


def short_principal_test():
    seen = {}
    cores = {}
    for n in range(1, 5):
        for h in range(1 << (n * (n + 1) // 2)):
            H = symmetric(n, h)
            # A full-support joint witness, if minimal, must be the all-one vector.
            ones = (1 << n) - 1
            if mv(H, ones):
                continue
            for k in range(3):
                for E in product(range(1 << n), repeat=k):
                    if mv(E, ones):
                        continue
                    if any(principal_bad(H, E, s) for s in range(1, ones)):
                        continue
                    assert n <= 2 ** (rank(E) + 1)
                    seen[k] = seen.get(k, 0) + 1
                    if k not in cores or len(cores[k][0]) < n:
                        cores[k] = H, E
    assert [len(cores[k][0]) for k in range(3)] == [2, 4, 4]
    print("principal minimal cores", seen, "k=0,1 sharp", cores[0], cores[1])
    # Replay the one-observer sharp radius in an actual graph if I+H is invertible.
    found = None
    n = 4
    for h in range(1 << 10):
        H = symmetric(n, h)
        B = add(H, tuple(1 << j for j in range(n)))
        if rank(B) != n:
            continue
        for e in range(1, 16):
            E = (e,)
            if principal_bad(H, E, 15) and not any(principal_bad(H, E, s) for s in range(1, 15)):
                found = H, E, inverse(B)
                break
        if found:
            break
    assert found
    print("radius four graph-realizable guarded core", found)


def rank_family_test():
    rng = Random(4284351)
    checks = 0
    degenerate = 0
    quotient_checks = 0
    for _ in range(420):
        n, s, k = rng.randrange(1, 6), rng.randrange(1, 8), rng.randrange(4)
        A = symmetric(n, rng.randrange(1 << (n * (n + 1) // 2)))
        C = tuple(rng.randrange(1 << n) for _ in range(k))
        u = tuple(rng.randrange(1 << n) for _ in range(s))
        v = tuple(rng.randrange(1 << k) for _ in range(s))
        base = 0
        R, D = A, C
        while True:
            x = next((x for x in range(1, 1 << n)
                      if mv(R, x) == 0 and any(dot(q, x) for q in u)), 0)
            if not x:
                break
            i = next(i for i, q in enumerate(u) if dot(x, q))
            B0, C0 = updates(R, D, u, v, 1 << i)
            assert rank(B0) == rank(R) + 1
            R, D, base = B0, C0, base ^ (1 << i)
        for f in range(1 << s):
            Bf, Cf = updates(A, C, u, v, f)
            actual = {x for x in range(1 << n) if mv(Bf, x) == mv(Cf, x) == 0}
            if rank(R) < n:
                # Independently check the fixed common radical and observer there.
                lspace = {x for x in range(1 << n) if mv(A, x) == 0 and not any(dot(q, x) for q in u)}
                assert lspace == {x for x in range(1 << n) if mv(R, x) == 0}
                assert actual & lspace == {x for x in lspace if mv(C, x) == 0}
                L = kernel_basis((*A, *u), n)
                L_observed = [mv(C, h) for h in L]
                Js = []
                for j in range(n):
                    if rank([*L, *Js, 1 << j]) > len(L) + len(Js):
                        Js.append(1 << j)
                assert len(L) + len(Js) == n
                if rank(L_observed) < len(L):
                    assert len(actual & lspace) > 1
                else:
                    J = [mv(Bf, h) for h in Js]
                    reduced_top = tuple(sum(dot(h, b) << j for j, b in enumerate(J)) for h in Js)
                    assert all(dot(a, b) == dot(Js[j], J[i])
                               for i, a in enumerate(Js) for j, b in enumerate(J))
                    C_allowed = set(span(L_observed))
                    # Direct quotient test plus unique lift in the complementary subspace.
                    reduced = 0
                    for y in range(1 << len(Js)):
                        q = 0
                        for j in coords(y):
                            q ^= Js[j]
                        is_good = mv(reduced_top, y) == 0 and mv(Cf, q) in C_allowed
                        lifts = [q ^ w for w in lspace if q ^ w in actual]
                        assert len(lifts) == int(is_good)
                        reduced += int(is_good)
                    assert reduced == len(actual)
                    quotient_checks += 1
                degenerate += 1
                continue
            inv = inverse(R)
            active = list(coords(base ^ f))
            bs = [mv(inv, u[i]) for i in active]
            H = tuple(sum((dot(u[t], b) ^ (j == l)) << l
                          for l, b in enumerate(bs)) for j, t in enumerate(active))
            E_cols = tuple(mv(D, b) ^ v[t] for t, b in zip(active, bs))
            E = tuple(sum((e >> j & 1) << l for l, e in enumerate(E_cols)) for j in range(k))
            image = set()
            for z in range(1 << len(active)):
                if mv(H, z) == mv(E, z) == 0:
                    x = 0
                    for l in coords(z):
                        x ^= bs[l]
                    image.add(x)
            assert image == actual
            checks += 1
    assert checks > 10000 and degenerate > 100
    print("guarded update bijections", checks, "common radical checks", degenerate,
          "injective-observer quotient checks", quotient_checks)


def from_formula(n, clauses):
    # Initial variable/complement pairs are followed by all clause slots.
    E, m, flags = [], [], []
    nv = 0
    copies = [[] for _ in range(n)]

    def fresh():
        nonlocal nv
        nv += 1
        return nv - 1

    def row(indices):
        bits = 0
        for i in indices:
            bits ^= 1 << i
        E.append(bits)

    for i in range(n):
        a, b, t = fresh(), fresh(), fresh()
        copies[i].append(a)
        flags.append(t)
        row([a, b, t])
        m.append((a, b))
    for clause in clauses:
        t = fresh()
        flags.append(t)
        p = [fresh() for _ in range(3)]
        for i, u in zip(clause, p):
            copies[i].append(u)
        row([*p, t])
        for i, j in combinations(range(3), 2):
            a, b = fresh(), fresh()
            copies[clause[i]].append(a)
            copies[clause[j]].append(b)
            m.append((a, b))
    for group in [flags, *copies]:
        for a, b in zip(group, group[1:]):
            row([a, b])
    K = [0] * nv
    for i, j in m:
        assert K[i] == K[j] == 0
        K[i], K[j] = 1 << j, 1 << i
    A = tuple([1 << (nv + i) for i in range(nv)]
              + [(1 << i) | (K[i] << nv) for i in range(nv)])
    C = tuple([e << nv for e in E]
              + [(1 << i) | (((1 << i) ^ K[i]) << nv) for i in range(nv)])
    assert max(r.bit_count() for r in C) <= 4
    assert max(sum(r >> j & 1 for r in C) + A[j].bit_count() for j in range(2 * nv)) <= 6
    return A, C, K, tuple(E)


def kernel_basis(rows, n):
    # Row-reduced exact nullspace, independent of the rank() routine above.
    a = list(rows)
    piv = []
    r = 0
    for j in range(n):
        i = next((i for i in range(r, len(a)) if a[i] >> j & 1), None)
        if i is None:
            continue
        a[r], a[i] = a[i], a[r]
        for l in range(len(a)):
            if l != r and a[l] >> j & 1:
                a[l] ^= a[r]
        r += 1
        piv.append(j)
    return [1 << j | sum(dot(a[i], 1 << j) << c for i, c in enumerate(piv))
            for j in range(n) if j not in piv]


def span(a):
    xs = [0]
    for x in a:
        xs += [z ^ x for z in xs]
    return xs


def graph_test():
    rng = Random(823193)
    instances = [(1, ()), (1, ((0, 0, 0),)), (2, ((0, 0, 1),))]
    for n in range(1, 4):
        ts = list(combinations_with_replacement(range(n), 3))
        for size in range(4):
            instances.extend((n, cs) for cs in combinations(ts, size))
    for _ in range(120):
        n = rng.randrange(1, 10)
        instances.append((n, tuple(tuple(rng.randrange(n) for _ in range(3))
                                   for _ in range(rng.randrange(1, 12)))))
    witness_count = 0
    assignments = 0
    for n, clauses in instances:
        A, C, K, E = from_formula(n, clauses)
        r = len(K)
        assert not any(mv(C, a) for a in kernel_basis(C, 2 * r))
        ans = {a for a in span(kernel_basis(C, 2 * r))
               if a and not mv(A, a) & ~a}
        sats = {x for x in range(1 << n)
                if all(sum(x >> i & 1 for i in clause) == 1 for clause in clauses)}
        # The representative for each variable is the first slot of its initial triple.
        got = set()
        for a in ans:
            z = a >> r
            assert z and not mv(E, z)
            assert not (mv(K, z) & z)
            assert mv(A, a) == (z | z << r)
            got.add(sum((z >> (3 * i) & 1) << i for i in range(n)))
        assert len(ans) == len(got) and got == sats
        assignments += 1 << n
        witness_count += len(ans)
    print("bounded-degree graph formula images", len(instances), assignments, witness_count)


def cyclo_pow_add(out, power, v):
    j = power % 8
    out[j % 4] += v if j < 4 else -v


def graph_born_test():
    # Exact direct amplitudes in Z[w]/(w^4+1), w=exp(i*pi/4).
    rng = Random(981933)
    nb = 0
    for _ in range(180):
        m, k = rng.randrange(1, 6), rng.randrange(3)
        A = symmetric(m, rng.randrange(1 << (m * (m + 1) // 2)))
        A = tuple(row & ~(1 << j) for j, row in enumerate(A))
        C = tuple(rng.randrange(1 << m) for _ in range(k))
        exact_all = True
        for s in range(1 << m):
            prob = [0] * 4
            for b in range(1 << k):
                psi = [0] * 4
                for a in range(1 << m):
                    edge_parity = sum(dot(A[i] & ((1 << i) - 1), a) for i in coords(a)) % 2
                    f = edge_parity ^ dot(b, mv(C, a)) ^ dot(s, a)
                    cyclo_pow_add(psi, -a.bit_count(), (-1)**f)
                for i, left in enumerate(psi):
                    for j, right in enumerate(psi):
                        cyclo_pow_add(prob, i - j, left * right)
            exact_all &= prob == [1 << (m + k), 0, 0, 0]
            nb += 1
        assert exact_all == (not any(not mv(C, a) and not mv(A, a) & ~a
                                   for a in range(1, 1 << m)))
    print("direct cyclotomic record probabilities", nb)


if __name__ == "__main__":
    short_principal_test()
    rank_family_test()
    graph_test()
    graph_born_test()
    print("PASS guarded axis recognition")
