#!/usr/bin/env python3
"""Exact finite checks for critical-face-rank-poset.md; stdlib only."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product


def span(vectors):
    h = {0}
    for v in vectors:
        h |= {x ^ v for x in h}
    return frozenset(h)


def dim(h):
    n = len(h)
    assert n and n & (n - 1) == 0
    return n.bit_length() - 1


def mapv(cols, x):
    y = 0
    for i, b in enumerate(cols):
        if x >> i & 1:
            y ^= b
    return y


def coords(basis):
    return {mapv(basis, x): x for x in range(1 << len(basis))}


def subspaces(n):
    layer = {frozenset({0})}
    yield from layer
    for _ in range(n):
        layer = {h | {x ^ a for a in h} for h in layer for x in range(1 << n) if x not in h}
        yield from layer


def face_check(groups, loads, layer_data):
    """Each supplied layer is (label mask, a basis of the chosen complement)."""
    labels, dims = len(groups), [len(b) for _, b in layer_data]
    basis = tuple(v for _, b in layer_data for v in b)
    assert len(coords(basis)) == 1 << sum(dims)
    crd = coords(basis)
    layer_masks = [((1 << d) - 1) << sum(dims[:i]) for i, d in enumerate(dims)]
    tight = set()
    for tag in range(1 << labels):
        r = dim(span(v for e, g in enumerate(groups) if tag >> e & 1 for v in g))
        l = sum(a for e, a in enumerate(loads) if tag >> e & 1)
        assert l <= r
        if l == r:
            tight.add(tag)
    parents = []
    for j, (tag, _) in enumerate(layer_data):
        V = span(v for e, g in enumerate(groups) if tag >> e & 1 for v in g)
        used = 0
        for x in V:
            used |= crd[x]
        assert used >> sum(dims[:j+1]) == 0
        parents.append(tuple(i for i in range(j) if used & layer_masks[i]))
    ideals = {
        sum(tag for i, (tag, _) in enumerate(layer_data) if h >> i & 1)
        for h in range(1 << len(dims))
        if all(not (h >> j & 1) or all(h >> i & 1 for i in P) for j, P in enumerate(parents))
    }
    assert ideals == tight
    return len(tight), parents


def pure(x, z, r):
    return sum(x << (r * i) for i in range(z.bit_length()) if z >> i & 1)


def shape_check(groups, loads, layer_data, t):
    basis = tuple(v for _, b in layer_data for v in b)
    r = len(basis)
    hist = Counter()
    for S in subspaces(r*t):
        As = [
            frozenset(z for z in range(1 << t) if all(pure(x, z, r) in S for x in g))
            for g in groups
        ]
        slack = dim(S) - sum(a * dim(L) for a, L in zip(loads, As))
        assert slack >= 0
        if slack:
            hist["strict"] += 1
            continue
        hist["eq"] += 1
        blocks = []
        for labelmask, b in layer_data:
            As_j = [As[i] for i in range(len(groups)) if labelmask >> i & 1]
            assert all(L == As_j[0] for L in As_j)
            blocks.extend(pure(x, z, r) for x in b for z in As_j[0])
        assert span(blocks) == S
        # The theorem compares the same quotient targets through their annihilators.
        for R in subspaces(r):
            ann1 = {z for z in range(1 << t) if all(pure(x, z, r) in S for x in R)}
            transform = coords(basis)
            mask = 0
            for x in R:
                mask |= transform[x]
            coordinates = [b[i] for i in range(r) if mask >> i & 1 for b in [basis]]
            ann2 = {z for z in range(1 << t) if all(pure(x, z, r) in S for x in coordinates)}
            assert ann1 == ann2
            hist["image"] += 1
    return hist


def quotient_transition_checks():
    count = 0
    for c, b, u in product(range(3), range(3), range(4)):
        old = span(1 << i for i in range(c))
        new = span(1 << (i+c) for i in range(b))
        for col in product(range(1 << (c+b)), repeat=u):
            B = [x & ((1 << c) - 1) for x in col]
            D = [x >> c for x in col]
            Y, Z, relation = span(B), span(D), span(col)
            H = frozenset(mapv(B, x) for x in range(1 << u) if mapv(D, x) == 0)
            quo = lambda v: min(v ^ h for h in relation)
            old_q = {quo(v) for v in old}
            new_q = {quo(v) for v in new}
            assert old_q & new_q == {quo(v) for v in Y}
            assert len(old_q) == len(old) // len(H)
            assert len(new_q) == len(Y)*len(new)//(len(H)*len(Z))
            assert (1 << (c+b)) // len(relation) == len(old_q)*len(new)//len(Z)
            count += 1
    return count


def state_distribution(parents, birth, cols):
    """Compare all ambient ancestor blocks to reduced maps with rational mass."""
    k = len(parents)
    anc = []
    marks = []
    live = 0
    positions = []
    for j, (P, a) in enumerate(zip(parents, birth)):
        I = set(P)
        for i in P:
            I.update(anc[i])
        anc.append(I)
        here = [1 << (live+i) for i in range(a)]
        live += a
        positions.append(here)
        marks.append(span(v for i in I | {j} for v in positions[i]))
    allowed = [span(v for i in anc[j] for v in positions[i]) for j in range(k)]
    choices = [sorted(allowed[j]) for j in range(k) for _ in range(cols[j])]
    ambient = Counter(live-dim(span(column)) for column in product(*choices))
    num = sum(ambient.values())
    ambient = {i: Q(w, num) for i, w in ambient.items()}
    # Only erased directions in the ambient birth labels are tracked. At each
    # step sample target columns after quotienting the visible parents' marks.
    states = {frozenset({0}): Q(1)}
    for j, P in enumerate(parents):
        y = span(x for i in P for x in marks[i])
        update = defaultdict(Q)
        for h, prob in states.items():
            img = {min(x ^ v for v in h) for x in y}
            for column in product(img, repeat=cols[j]):
                hh = span((*h, *column))
                update[hh] += prob / (len(img)**cols[j])
        states = update
    reduced = defaultdict(Q)
    for h, w in states.items():
        reduced[live-dim(h)] += w
    assert reduced == ambient and sum(ambient.values()) == 1
    return ambient, num


if __name__ == '__main__':
    chain = ([(1,), (2,), (3,), (4,), (6,)], [Q(1), Q(1,2), Q(1,2), Q(1,2), Q(1,2)],
             [(1,(1,)), (6,(2,)), (24,(4,))])
    diamond = ([(1,), (1,2), (1,4), (8,6)], [Q(1)]*4,
               [(1,(1,)), (2,(2,)), (4,(4,)), (8,(8,))])
    diamond_alt = (*diamond[:2], [(1,(1,)), (4,(5,)), (2,(3,)), (8,(14,))])
    multidim = ([(1,2), (3,), (4,3)], [Q(3,2), Q(1,2), Q(1)],
                [(3,(1,2)), (4,(4,))])
    f = [face_check(*x) for x in (chain, diamond, diamond_alt, multidim)]
    assert f[0] == (4, [(), (0,), (1,)])
    assert [x[0] for x in f] == [4, 6, 6, 3]
    h = [
        shape_check(*model, t) for model, t in
        ((chain,1),(chain,2),(diamond,1),(diamond_alt,1),(multidim,1),(multidim,2))
    ]
    assert [sum(s[k] for k in ("strict","eq")) for s in h] == [16,2825,67,67,16,2825]
    c = quotient_transition_checks()
    examples = [
        (f[0][1], (1,0,0), (0,0,1)),
        (f[0][1], (1,2,0), (1,2,2)),
        (f[1][1], (2,1,1,0), (0,1,2,2)),
        (f[2][1], (2,1,1,0), (0,1,2,2)),
        ([(),(),(),(0,2),(1,),(2,3,4)], (1,1,0,1,1,0), (0,0,1,1,1,2)),
    ]
    u = [state_distribution(*args) for args in examples]
    assert u[0][0] == {0: Q(1,2), 1: Q(1,2)}
    print("PASS tight sets:", [x[0] for x in f])
    print("PASS left equality/image types:", [(x["eq"], x["strict"], x["image"]) for x in h])
    print("PASS exact quotient transitions:", c)
    print("PASS finite Markov experiments/ancestor matrices:", [x[1] for x in u])
