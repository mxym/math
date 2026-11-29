#!/usr/bin/env python3
"""Exact sorted-run and joint-block fixtures, using ordinary state coordinates."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, lcm, prod


def partitions(n, cap):
    for r in range(1, min(n, cap) + 1):
        for cuts in combinations(range(1, n), r - 1):
            yield (0, *cuts, n)


def key(word, cuts):
    return tuple(sum(word[i:j]) for i, j in zip(cuts, cuts[1:]))


def sorted_run_and_kernel_panels():
    triangular = basis = null_tests = 0
    for k in range(1, 9):
        words = list(product(range(2), repeat=k))
        descending = {w: [i for i in range(1, k) if w[i - 1] > w[i]]
                      for w in words}
        for w, desc in descending.items():
            cuts = (0, *desc, k)
            assert len(desc) <= k // 2
            desired = key(w, cuts)
            assert next(v for v in words if key(v, cuts) == desired) == w
            triangular += 1
        for cap in range(1, 1 + k // 2):
            tests = list(partitions(k, cap))
            for w, desc in descending.items():
                if len(desc) < cap:
                    continue
                vec = {}
                for flips in product(range(2), repeat=cap):
                    v = list(w)
                    for i, toggle in zip(desc, flips):
                        if toggle:
                            v[i - 1:i + 1] = 0, 1
                    vec[tuple(v)] = (-1) ** sum(flips)
                assert max(vec) == w and len(vec) == 2 ** cap and vec[w] == 1
                basis += 1
                for cuts in tests:
                    pools = defaultdict(int)
                    for v, sign in vec.items():
                        pools[key(v, cuts)] += sign
                    assert not any(pools.values())
                    null_tests += 1
    return triangular, basis, null_tests


def eyes(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def row(v, A):
    return [sum(x * y for x, y in zip(v, a)) for a in zip(*A)]


def mul(A, B):
    return [row(v, B) for v in A]


def inverse(A):
    d = len(A)
    R = [[F(x) for x in v + e] for v, e in zip(A, eyes(d))]
    for i in range(d):
        j = next(j for j in range(i, d) if R[j][i])
        R[j], R[i] = R[i], R[j]
        R[i] = [v / R[i][i] for v in R[i]]
        for j in range(d):
            if j != i:
                R[j] = [v - R[j][i] * w for v, w in zip(R[j], R[i])]
    return [v[d:] for v in R]


def int_model(B, pi, witness, c):
    d = len(pi)
    P = [[B[0][i][j]+B[1][i][j] for j in range(d)] for i in range(d)]
    assert all(sum(v) == 1 for v in P) and row(pi, P) == pi
    assert row(pi, B[1]) and 0 < sum(row(pi, B[1])) < 1
    assert min(x for v in P for x in v) > 0
    assert min(x for A in B for v in A for x in v) >= 0
    D = lcm(*(x.denominator for A in B for v in A for x in v))
    S = lcm(*(x.denominator for x in pi))
    return [[[int(D*x) for x in v] for v in A] for A in B], D, \
        [int(S*x) for x in pi], S, witness, c


def edge(b, extra, used, p):
    d = 3*b + 2 + extra
    units = eyes(d)
    cols = [[1] * d] + [[x-y for x, y in zip(u, units[-1])] for u in units[:-1]]
    H = list(map(list, zip(*cols)))
    Hi = inverse(H)
    pi = Hi[0]
    a, endpoint = 1, 1
    matrices = [[[0] * d for i in range(d)] for j in range(2)]
    for j in range(b):
        x, y, z = 2+3*j, 3+3*j, 4+3*j
        matrices[0][x][endpoint] = matrices[1][y][endpoint] = 1
        matrices[1][z][x], matrices[0][z][y] = 1, -1
        endpoint = z
    for j in range(used):
        matrices[0][endpoint+1][endpoint] = 1
        endpoint += 1
    for j in range(2):
        matrices[j][0][endpoint] = matrices[j][a][0] = 2*j-1
    R = [mul(mul(H, M), Hi) for M in matrices]
    gain = min(p, 1-p) / (3*d*max(1, *(abs(x) for A in R for v in A for x in v)))
    B = [[[([1-p, p][j]/d)+gain*x for x in v] for v in R[j]] for j in range(2)]
    assert min(x for A in B for v in A for x in v) > 0
    w = (1,) + (0,)*used + (1, 0)*b + (1,)
    sign = gain ** len(w)
    return int_model(B, pi, w, sign)


def state(b, extra0, extra1, used, p):
    d0, d1 = 2*b+1+extra0, 2*b+1+extra1
    d = d0+d1
    labels = [0]*d0 + [1]*d1
    units = eyes(d)
    cols = [[1]*d, [t-p for t in labels]]
    slots = []
    for t, ix in enumerate((list(range(d0)), list(range(d0, d)))):
        slots.append([])
        for i in ix[:-1]:
            slots[-1].append(len(cols))
            cols.append([x-y for x,y in zip(units[i], units[ix[-1]])])
    H = list(map(list, zip(*cols)))
    Hi = inverse(H)
    pi = Hi[0]
    assert pi == [(1-p)/d0]*d0 + [p/d1]*d1
    C = [[0]*d for _ in range(d)]
    ends = [1]
    for j in range(b):
        x0, y0 = slots[0][2*j:2*j+2]
        x1, y1 = slots[1][2*j:2*j+2]
        for e in ends:
            C[x1][e] = C[y0][e] = 1
        C[x0][x1], C[y1][y0] = 1, -1
        ends = [x0, y1]
    tail = ([(i, 1) for i in slots[1][2*b:]] + [(i, 0) for i in slots[0][2*b:]])[:used]
    for i, _ in tail + [(1, -1)]:
        for e in ends:
            C[i][e] = 1
        ends = [i]
    R = mul(mul(H, C), Hi)
    gain = min(pi)/(3*max(1, *(abs(x) for v in R for x in v)))
    P = [[base+gain*x for base,x in zip(pi,v)] for v in R]
    B = [[[x*int(s == t) for s,x in zip(labels,v)] for v in P] for t in range(2)]
    w = (1,) + tuple(t for _,t in reversed(tail)) + (0, 1)*b + (1,)
    sign = p*(1-p)*gain**(len(w)-1)
    return int_model(B, pi, w, sign)


def partition_counts(M, cuts, p):
    B, D, start, S, _, _ = M
    state = {(): start}
    lengths = [j-i for i,j in zip(cuts,cuts[1:])]
    for n in lengths:
        state = {k+(0,):v for k,v in state.items()}
        for _ in range(n):
            nxt = {}
            for ks, v in state.items():
                for t in (0, 1):
                    idx = ks[:-1]+(ks[-1]+t,)
                    a = row(v, B[t])
                    if idx in nxt:
                        nxt[idx] = [x+y for x,y in zip(nxt[idx],a)]
                    else:
                        nxt[idx] = a
            state = nxt
    n, Dn = cuts[-1], S*D**cuts[-1]
    assert len(state) == prod(x+1 for x in lengths)
    target = [p**k*(1-p)**(n-k) for k in range(n+1)]
    return len(state), sum(F(sum(v),Dn) != target[sum(k)]*prod(comb(x,y) for x,y in zip(lengths,k))
                           for k,v in state.items())


def shorter_and_first(M, p):
    B, D, start, S, w, sign = M
    assert sum(F(x, S*D) for x in row(start,B[1])) == p
    live = [(0,start)]
    for n in range(1,len(w)):
        live = [(k+t,row(v,B[t])) for k,v in live for t in (0,1)]
        po = [p**k*(1-p)**(n-k) for k in range(n+1)]
        assert all(F(sum(v),S*D**n)==po[k] for k,v in live)
    v = start
    for t in w:
        v = row(v,B[t])
    prob = F(sum(v), S*D**len(w))
    assert prob - p**sum(w)*(1-p)**(len(w)-sum(w)) == sign
    return 2*(len(live)-1)


def run():
    print("Sorted-run pivots / independent kernel vectors / exact kernel tests:",
          *sorted_run_and_kernel_panels())
    panels = partitions_good = coeffs = words_good = split = 0
    for b in (2, 3):
        for p in (F(1,2), F(3,7)):
            for used in (0,1,2):
                for M in (edge(b,2,used,p), state(b,1,1,used,p)):
                    k = len(M[4])
                    assert k == 2*b+2+used
                    words_good += shorter_and_first(M,p)
                    for n in range(1,k+3):
                        for cuts in partitions(n,b):
                            c,f = partition_counts(M,cuts,p)
                            assert f==0
                            partitions_good += 1
                            coeffs += c
                    cuts = (0,*(used+2+2*j for j in range(b)),k)
                    c,f = partition_counts(M,cuts,p)
                    assert f>0
                    split += 1
                    panels += 1
    print("Positive models / joint partitions / coefficients / shorter ordered words / detecting extra blocks:",
          panels, partitions_good, coeffs, words_good, split)


if __name__ == "__main__":
    run()
