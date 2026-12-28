#!/usr/bin/env python3
"""Rank 38. At most 28 Fano lines in any family avoiding absolute product two.
Zhang, Yongxian. Python 3.10+, C++17. No external packages.
"""
import os
import subprocess
import tempfile
from itertools import combinations, permutations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
ALLOWED = (1, 4, 6, 3)
LIFT = {1: 1, 4: 4, 6: -1, 3: -4}


def invert(a):
    n = len(a)
    g = [list(row) + [int(i == j) for j in range(n)] for i, row in enumerate(a)]
    d = 1
    for i in range(n):
        j = next((r for r in range(i, n) if g[r][i]), None)
        if j is None:
            return None, 0
        if i != j:
            g[i], g[j] = g[j], g[i]
            d *= -1
        d = d * g[i][i] % 7
        t = pow(g[i][i], -1, 7)
        g[i] = [x * t % 7 for x in g[i]]
        for k in range(n):
            if i != k:
                g[k] = [(x - g[k][i]*y) % 7 for x, y in zip(g[k], g[i])]
    return [row[n:] for row in g], d


def matrices():
    edges = list(combinations(range(5), 2))
    seen = set()
    for word in product((1, 4), repeat=10):
        if word in seen:
            continue
        g = [[0]*5 for _ in range(5)]
        for (i, j), x in zip(edges, word):
            g[i][j] = g[j][i] = x
        seen.update(tuple(g[p[i]][p[j]] for i, j in edges)
                    for p in permutations(range(5)))
        yield g
    assert len(seen) == 1024


def basis(g):
    for m in (5, 4, 3):
        for b in combinations(range(5), m):
            c = [[g[i][j] for j in b] for i in b]
            inv, d = invert(c)
            if d:
                return b, inv, d
    raise ValueError('No anchor triple')


def dot(a, b):
    assert len(a) == len(b)
    return sum(x*y for x, y in zip(a, b)) % 7


def boards(g):
    b, inv, d = basis(g)
    r = 6 - len(b)
    diag = (1,)*(r-1) + (1 if d in (1, 2, 4) else 3,)
    others = [i for i in range(5) if i not in b]

    def convert(a):
        return tuple(dot(row, a) for row in inv)

    def dual(v):
        return tuple(x*y % 7 for x, y in zip(v, diag))

    pins = [tuple(g[i][j] for i in b) for j in others]
    # The remaining anchors project to a totally isotropic subspace.
    for j, p in zip(others, pins):
        for k, q in zip(others, pins):
            assert g[j][k] == dot(convert(p), q)
    space = list(product(range(7), repeat=r))
    zero = (0,)*r
    u = next((z for z in space if z != zero and dot(z, dual(z)) == 0), None)
    cases = [(zero,)*len(others)]
    if u is not None:
        for j in range(len(others)):
            for factors in product(range(7), repeat=len(others)-1-j):
                cases.append((zero,)*j + (u,) + tuple(
                    tuple(k*x % 7 for x in u) for k in factors))
    pool = []
    for a in product(ALLOWED[:2], *([ALLOWED]*(len(b)-1))):
        y = convert(a)
        for z in space:
            v = (a+z, y+dual(z))
            if dot(*v) == 0:
                pool.append(v)
    for aux in cases:
        yield [(x, v) for x, v in pool
               if all(dot(v, a+z) in ALLOWED for a, z in zip(pins, aux))]


def psd(a):
    # Exact symmetric elimination on integer Schur numerators.
    prev = 1
    for i, row in enumerate(a):
        pivot = row[i]
        if pivot < 0:
            return False
        if not pivot:
            if any(row[i+1:]):
                return False
            continue
        for j in range(i+1, len(a)):
            z = a[j]
            for k in range(j, len(a)):
                num = pivot*z[k] - row[j]*row[k]
                z[k], rem = divmod(num, prev)
                assert not rem
        prev = pivot
    return True


def run(binary, pts):
    data = [str(len(pts))]
    data.extend(' '.join(map(str, x+v)) for x, v in pts)
    answer = subprocess.check_output([binary], input='\n'.join(data)+'\n', text=True)
    lines = answer.splitlines()
    end, nodes, leaves = lines.pop().split()
    assert end == 'done' and int(leaves) == len(lines)
    for line in lines:
        idx = list(map(int, line.split()))
        assert len(idx) == len(set(idx)) == 24 and min(idx) >= 0
        a = [[0]*24 for _ in idx]
        for i, t in enumerate(idx):
            a[i][i] = 14
            for j in range(i+1, len(idx)):
                a[i][j] = LIFT[dot(pts[t][0], pts[idx[j]][1])]
        assert not psd(a)
    return int(nodes), len(lines)


def main():
    assert __debug__
    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp) / 'cliques'
        subprocess.run([os.environ.get('CXX', 'c++'), '-std=c++17', '-O3',
                        str(HERE/'cliques.cpp'), '-o', str(binary)], check=True)
        catalog = list(matrices())
        assert len(catalog) == 34
        total = [0, 0, 0]
        for i, g in enumerate(catalog):
            for j, pts in enumerate(boards(g)):
                nodes, leaves = run(binary, pts)
                total = [total[0]+1, total[1]+nodes, total[2]+leaves]
                print(i, j, len(pts), nodes, leaves, flush=True)
        assert total == [45, 79516433, 28550]
        print('VERIFIED', len(catalog), *total, 'PSD 0')


if __name__ == '__main__':
    main()
