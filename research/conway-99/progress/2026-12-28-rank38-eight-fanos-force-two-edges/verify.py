"""Rank 38. Check eight Fano lines at a site with at most two product-two pairs."""

from collections import Counter
from fractions import Fraction
import hashlib
from itertools import combinations, product
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
CHECK = ROOT.parent / "2026-12-24-rank38-eight-and-fiftysix" / "verify.js"
PRICE = ROOT.parent / "2026-12-28-rank38-fano55-and-no018-337"


def rank(cols, t):
    rows = [sum(1 << i for i, a in enumerate(cols) if a >> j & 1) for j in range(t)]
    mat = [
        [0 if i == j else 1 << (x & y).bit_count() for i, x in enumerate(rows)]
        for j, y in enumerate(rows)
    ]
    k = 0
    mat0 = [a[:] for a in mat]
    for j in range(t):
        if (p := next((p for p in range(k, t) if mat[p][j]), None)) is None:
            continue
        mat[k], mat[p] = mat[p], mat[k]
        for a in range(k + 1, t):
            f = mat[a][j] * pow(mat[k][j], -1, 7) % 7
            mat[a] = [(x - f * y) % 7 for x, y in zip(mat[a], mat[k])]
        k += 1
    return k, mat0


def accept(a, t):
    r, M = rank(a, t)
    if r < 6:
        return True
    assert r == 6
    D = [x[:] for x in M]
    det = 1
    for i in range(6):
        p = next((j for j in range(i, t) if D[j][j]), None)
        if p == None:
            # Use a two-coordinate sum as the next basis vector.
            k, j = next((k, j) for k in range(i, t) for j in range(k + 1, t) if D[k][j])
            for l in range(i, t):
                D[k][l] = (D[k][l] + D[j][l]) % 7
            for l in range(i, t):
                D[l][k] = (D[l][k] + D[l][j]) % 7
            p = k
        D[i], D[p] = D[p], D[i]
        for v in D:
            v[i], v[p] = v[p], v[i]
        det = det * D[i][i] % 7
        for j in range(i + 1, t):
            f = D[j][i] * pow(D[i][i], -1, 7) % 7
            for l in range(i + 1, t):
                D[j][l] = (D[j][l] - f * D[i][l]) % 7
    return det in (1, 2, 4)


def canon(a, t):
    def key(x):
        return tuple(
            sorted(
                (z.bit_count(), tuple(sorted((z & w).bit_count() for w in a)))
                for z in a
                if z >> x & 1
            )
        )

    p = sorted(range(t), key=key)
    return tuple(sorted(sum(((x >> j) & 1) << i for i, j in enumerate(p)) for x in a))


def canmate(a):
    if not a:
        return True
    x, *q = a
    for i, y in enumerate(q):
        if not (x & y) and (i == 0 or q[i - 1] != y):
            if canmate(q[:i] + q[i + 1 :]):
                return True
    return False


def ext(a, t, odd):
    rows = [sum(1 << i for i, v in enumerate(a) if v >> j & 1) for j in range(t)]
    for pick in combinations(range(14), 4):
        if any(i and a[i] == a[i - 1] and (i - 1) not in pick for i in pick):
            continue
        z = sum(1 << i for i in pick)
        m = [(z & x).bit_count() for x in rows]
        if max(m, default=0) > 2 or m.count(1) != odd:
            continue
        if any((a[i] & a[j]).bit_count() >= 3 for i, j in combinations(pick, 2)):
            continue
        v = tuple(sorted(x | ((1 << t) if i in pick else 0) for i, x in enumerate(a)))
        if max(x.bit_count() for x in v) > 6:
            continue
        yield v


def step(a, t, o):
    c = set()
    ct = Counter()
    for v in a:
        for z in ext(v, t, o):
            if t >= 6 and rank(z, t + 1)[0] > 6:
                continue
            c.add(canon(z, t + 1))
    d = {v for v in c if canmate(v) and accept(v, t + 1)}
    for v in d:
        ct[(sum(x.bit_count() * (x.bit_count() - 1) // 2 for x in v) - o) // 2] += 1
    print("step", t + 1, o, len(c), len(d), ct, flush=True)
    return d


def mate(v):
    def rec(r):
        if not r:
            yield []
            return
        i = r[0]
        for k, j in enumerate(r[1:], 1):
            if v[i] & v[j] or (k > 1 and v[j] == v[r[k - 1]]):
                continue
            for m in rec(r[1:k] + r[k + 1 :]):
                yield [(i, j)] + m

    seen = set()
    for d in rec(list(range(14))):
        c = tuple(sorted((v[i], v[j]) for i, j in d))
        if c not in seen:
            seen.add(c)
            yield d


def generate(v, M):
    rows = [sum(1 << i for i, t in enumerate(v) if t >> j & 1) for j in range(8)]

    def match(m):
        q = [a for a in M if not (1 << a[0] | 1 << a[1]) & m]
        assert len(q) == 3
        for a, b, c in product(*[(p, p[::-1]) for p in q]):
            l = [(a[0], b[0]), (a[1], c[0]), (b[1], c[1])]
            if all(not (v[i] & v[j]) for i, j in l):
                yield tuple(sorted(tuple(sorted(y)) for y in l))

    masks = [list(match(r)) for r in rows]
    for i, j in combinations(range(8), 2):
        if (rows[i] & rows[j]).bit_count() == 1 and not any(
            ((rows[i] >> x) & (rows[j] >> y) & 1)
            or ((rows[i] >> y) & (rows[j] >> x) & 1)
            for x, y in M
        ):
            return
    D = [None] * 8

    def rec(todo, used):
        if not todo:
            yield [0, 0, 0, 0, M, rows, D[:]]
            return
        j, q = min(
            ((j, [u for u in masks[j] if not used.intersection(u)]) for j in todo),
            key=lambda e: len(e[1]),
        )
        for m in q:
            D[j] = m
            yield from rec(todo - {j}, used.union(m))

    yield from rec(set(range(8)), set())


def stock():
    p = json.loads((PRICE / "prices0.json").read_text())
    for key, den, base, mult, cap, answer in [
        ("B", 27171923, 114543981566, 4568617, 402569422, 4255),
        ("gap", 7822, 14374839, 1967, Fraction(471023, 2), 1896),
    ]:
        rows = {name: Fraction(q) for kind, name, q in p[key] if kind == "i"}
        assert rows["cap55"] * den == cap and rows["minor"] * den == mult
        assert 2 * cap >= 93 * mult
        num = base + 230 * mult
        assert (num + den - 1) // den == answer
        print(key, num, den, answer)


def main():
    if not __debug__:
        raise RuntimeError("enable assertions")
    assert (
        hashlib.sha256(CHECK.read_bytes()).hexdigest()
        == "d443f36f62c26e9e5fb69a3b81fa4b58038afee6642756eebe252a242a821a86"
    )
    stock()
    a = {(0,) * 14}
    for t in range(7):
        a = step(a, t, 0)
        if t == 5:
            six = a
    queues = [[], [], [], []]
    for odd in (0, 1):
        group = step(a, 7, odd)
        assert len(group) == (1 if odd else 89)
        for idx, v in enumerate(sorted(group)):
            # Split the output in the same order as the four recorded input files.
            category = 3 if odd else min(2, idx)
            for m in mate(v):
                for z in generate(v, m):
                    if category == 2:
                        z[0] = idx
                    queues[category].append((json.dumps(z) + "\n").encode())
    # Two pairs sharing a row can both be introduced at the last step.
    # For disjoint pairs put one endpoint of each in the last two rows.
    touching = step(a, 7, 2)
    others = step(step(six, 6, 1), 7, 1)

    def disjoint(v):
        rows = [
            sum(1 << i for i, value in enumerate(v) if value >> j & 1) for j in range(8)
        ]
        return (
            len(
                {
                    k
                    for i, j in combinations(range(8), 2)
                    if (rows[i] & rows[j]).bit_count() == 1
                    for k in (i, j)
                }
            )
            == 4
        )

    both = touching | {v for v in others if disjoint(v)}
    assert len(both) == 26
    queues.append([])
    for idx, v in enumerate(sorted(both)):
        for m in mate(v):
            for z in generate(v, m):
                z[0] = idx
                queues[4].append((json.dumps(z) + "\n").encode())
    expected = (
        (392, "5674ae974b011e5475d4d1b7dfaa20ba4360afae5c8867d849f10f7354538137"),
        (392, "71d857d10a8e1074404b34965183548e3401ed17714f7c82006f1433f500e21b"),
        (192, "db35a0997f6e0d50bbb4e609c8b54a23d1322f9a2d7420eb6fc538f199ef4883"),
        (32, "f53408c4d01541dd59d83a477a9b784df662871b08f556497658d3ada453be1d"),
        (320, "e99f115444f5fd5a6cc5b33a65060e9529e9e7236b5b7cd5782c44f3a353c075"),
    )
    for group, (count, digest) in zip(queues, expected):
        assert len(group) == count
        assert hashlib.sha256(b"".join(group)).hexdigest() == digest
        print("input", count, digest, flush=True)
    if sys.argv[1:] == ["--inputs"]:
        print("Partial check, no graph tests")
        return
    assert not sys.argv[1:]
    for group in [queues[0] + queues[1], queues[2], queues[3]] + [
        queues[4][i : i + 40] for i in range(0, 320, 40)
    ]:
        subprocess.run(
            ["node", CHECK, str(len(group))], input=b"".join(group), check=True
        )


if __name__ == "__main__":
    main()
