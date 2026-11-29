"""Small exact replays for FactorNeutralPauliMixer.md; no dependencies."""
from collections import Counter, deque
from itertools import combinations, product


def require(c):
    if not c:
        raise RuntimeError("certificate failed")


ZERO = (0,) * 8
ONE = (1,) + (0,) * 7


def scale(a, k):
    return tuple(k * x for x in a)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def zpower(a, r):
    ans = [0] * 8
    for i, v in enumerate(a):
        j = (i + r) % 16
        ans[j % 8] += -v if j >= 8 else v
    return tuple(ans)


def multiply(a, b):
    ans = [0] * 8
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            k = i + j
            ans[k % 8] += u * (-v if k >= 8 else v)
    return tuple(ans)


def conj(a):
    return (a[0],) + tuple(-a[8 - i] for i in range(1, 8))


COS = add(zpower(ONE, 1), zpower(ONE, -1))
ISIN = add(zpower(ONE, 1), scale(zpower(ONE, -1), -1))


def pivot(P, n):
    return P & ((1 << n) - 1), P >> n


def symp(a, b, n):
    x, z = pivot(a, n)
    y, w = pivot(b, n)
    return ((x & w) ^ (y & z)).bit_count() & 1


def trans(a, b, n):
    return a ^ b if symp(a, b, n) else a


def pauli(A, P, n):
    x, z = pivot(P, n)
    i = (x & z).bit_count()
    out = [ZERO] * len(A)
    for v, a in enumerate(A):
        out[v ^ x] = zpower(a, 4 * i + 8 * ((v & z).bit_count() & 1))
    return out


def rot(A, P, sign, n):
    return [add(multiply(a, COS), scale(multiply(b, ISIN), sign))
            for a, b in zip(A, pauli(A, P, n))]


def no_state(n):
    return [ONE] + [ZERO] * ((1 << n) - 1)


def state(n, axes, signs):
    out = no_state(n)
    for j, P in enumerate(axes):
        out = rot(out, P, -1 if signs >> j & 1 else 1, n)
    return out


def square(a):
    return multiply(a, a)


def norm(a):
    return multiply(a, conj(a))


def total(A):
    out = ZERO
    for a in A:
        out = add(out, a)
    return out


def expectation(A, P, n):
    a = total(multiply(conj(x), y) for x, y in zip(A, pauli(A, P, n)))
    require(a == conj(a))
    return a


def backwards(Q, axes, n):
    cur = {Q: 1}
    for P in reversed(axes):
        nxt = Counter()
        for v, w in cur.items():
            nxt[v] += w
            nxt[trans(v, P, n)] += w
        cur = nxt
    return cur


def sign_reps(n, axes):
    gauges = []
    for j in range(1 << n):
        gauges.append(sum(((P & j).bit_count() & 1) << i for i, P in enumerate(axes)))
    ident = {s: min(s ^ g for g in gauges) for s in range(1 << len(axes))}
    return ident, len(set(gauges))


def exact_second(n, axes):
    t = len(axes)
    ident, r = sign_reps(n, axes)
    tbl = {s: state(n, axes, s) for s in ident}
    for v in tbl.values():
        require(total(map(norm, v)) == scale(ONE, 4**t))
    tests = 0
    for Q in range(1 << (2 * n)):
        D = {s: square(expectation(v, Q, n)) for s, v in tbl.items()}
        require(all(w == D[ident[s]] for s, w in D.items()))
        require(total(D.values()) == scale(total(D[s] for s in set(ident.values())), r))
        c = backwards(Q, axes, n)
        a = sum(w for v, w in c.items() if not pivot(v, n)[0])
        require(total(D.values()) == scale(ONE, a * 16**t))
        tests += 1
    # A separate computational-basis probability tally checks the cleanup
    # Fourier normalization, for every cleanup size and representative.
    for l in range(n + 1):
        outs = 1 << l
        for s in set(ident.values()):
            A = tbl[s]
            cm = [total(norm(a) for v, a in enumerate(A) if v % outs == z)
                  for z in range(outs)]
            require(scale(total(map(square, cm)), outs) ==
                    total(square(expectation(A, u << n, n)) for u in range(outs)))
    return tests, len(tbl), len(set(ident.values()))


def sites(n):
    triples = [(1 << i, 1 << (i + n), (1 << i) | (1 << (i + n))) for i in range(n)]
    return tuple(a for x in triples for a in x) + tuple(a ^ b
                 for x, y in combinations(triples, 2) for a, b in product(x, y))


def schedule(n):
    G = sites(n)
    I = tuple(1 << i for i in range(2 * n))
    dist = {I: 0}
    todo = deque([I])
    vmax = 0
    while todo:
        A = todo.popleft()
        d = dist[A] + 1
        for p in G:
            B = tuple(trans(v, p, n) for v in A)
            if B not in dist:
                dist[B] = d
                todo.append(B)
                vmax = max(vmax, d)
    known = (1 << (n * n))
    for j in range(1, n + 1):
        known *= (1 << (2 * j)) - 1
    require(len(dist) == known and vmax <= 30 * n * n)
    require(len({A[0] for A in dist}) == (1 << (2 * n)) - 1)
    # Sweep transitions are integer counts with known exact dyadic denominator.
    t = 1 << len(G)
    k = (1 << (2 * n)) - 1
    for w in range(1, k + 1):
        have = {w: 1}
        prev = 2 * k
        denom = 1
        for sweep in range(8):
            one = Counter()
            for v, n0 in have.items():
                for v1, n1 in backwards(v, G, n).items():
                    one[v1] += n0 * n1
            have = one
            denom *= t
            delta = sum(abs(k * have.get(v, 0) - denom) for v in range(1, k + 1))
            require(delta <= prev * (t if sweep else denom))
            prev = delta
        require(delta * 20 < k * denom)
    return known, vmax


def cleanup_check(k):
    # m=2: one relative bias calibration pair; k−1 unused spectator zeros.
    n = 3 + k
    A = rot(no_state(n), 1, 1, n)
    B = [ZERO] * (1 << n)
    for v, a in enumerate(A):
        B[v ^ ((v & 1) << 1)] = a
    A = rot(B, 1, -1, n)
    # Two calibration-site magic preparations.
    for P in (4, 8):
        A = rot(A, P, 1, n)
    old = A
    for P in (3, 2 | (4 << n), 8 | (1 << n)):
        A = rot(rot(A, P, 1, n), P, -1, n)
    require(A == [scale(a, 4**3) for a in old])
    # Workspace first bit 0, first marker 0 (Z+), second marker 1 (Z−).
    p0, p1 = [total(norm(a) for v, a in enumerate(old)
                    if v & 13 == 8 and (v >> 1 & 1) == j) for j in range(2)]
    require(add(p0, p1) == scale(ONE, 24))  # /4^4 = 3/32 = (3/4)/8
    rel = add(p0, scale(p1, -1))
    require(rel != ZERO and 3 * (2 ** ((3 + k) - k)) == 24)


def main():
    variants = [
        (1, [1, 3, 2, 3]),
        (2, [1, 6, 5, 1, 2, 12]),
        (3, [1, 16, 20, 7, 32, 10]),
    ]
    checked = [exact_second(n, P) for n, P in variants]
    require(checked == [(4, 16, 8), (16, 64, 16), (64, 64, 8)])
    groups = [schedule(1), schedule(2)]
    for k in (1, 2, 3):
        cleanup_check(k)
    print("signed exact second moments and quotient counts:", checked)
    print("symplectic group order and actual maximum distance:", groups)
    print("neutral mixer and calibrated conditional cleanup: exact checks pass")


if __name__ == "__main__":
    main()
