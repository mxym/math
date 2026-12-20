"""Rank-free 35-point charts for a conflict cycle on eight height-two sites.
The cycle is h_0,...,h_7. Block i is the shared pair of h_i and h_(i+1).
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations, product

H, Z = range(8), range(11)
PAIRS = tuple(combinations(H, 2))
DIH = tuple(tuple((r + s*i) % 8 for i in H) for r in H for s in (1, -1))
IMAGE = tuple(tuple(sum(1 << g[i] for i in H if w >> i & 1)
                    for w in range(256)) for g in DIH)


def check(ok):
    if not ok:
        raise ValueError("catalogue or transcript mismatch")


def transpose(rows):
    return tuple(sum(((rows[i] >> j) & 1) << i for i in H) for j in H)


def mixed():
    # Block i consists of p_i,n_i. They already share two neighbours in H.
    rows = []
    def visit():
        i = len(rows)
        if i == 8:
            cols = transpose(rows)
            if (all(c.bit_count() == 4 for c in cols)
                and all((cols[j] & cols[k]).bit_count() == 2 - ((k-j) in (1, 7))
                        for j, k in PAIRS)):
                yield tuple(rows)
            return
        for w in range(256):
            if w.bit_count() != 4 or w >> i & 1:
                continue
            if all((v & w).bit_count() == 2 - ((i-j) in (1, 7))
                   for j, v in enumerate(rows)):
                rows.append(w)
                yield from visit()
                rows.pop()
    matrices = set(visit())
    check(len(matrices) == 8 and {transpose(r) for r in matrices} == matrices)
    for r in sorted(matrices):
        if r <= transpose(r):
            yield "mixed-" + str(r[0]), r, tuple((1 << i) | (1 << (i+8)) for i in H)


def pure():
    # Even blocks positive, odd blocks negative. The 4 by 4 table specifies
    # which permutation of a negative pair is seen by each positive pair.
    blocks = tuple(3 << ((i // 2)*2 + 8*(i % 2)) for i in H)
    for perm in permutations((1, 2, 3)):
        rows = []
        for i in range(4):
            for a in range(2):
                rows.append(sum(1 << (2*j + (a ^ int(i > 0 and j not in (0, perm[i-1]))))
                                for j in range(4)))
        yield "cube-" + "".join(map(str, perm)), tuple(rows), blocks


def word_sets():
    # The two size-four masks, the sixteen size-three masks and the twenty
    # size-two masks are selected directly on the ordered cycle.
    pool = {k: [m for m in range(256) if m.bit_count() == k
                and not (m & (m << 1)) and m & 129 != 129] for k in (2, 3, 4)}
    check([len(pool[k]) for k in (2, 3, 4)] == [20, 16, 2])
    for t in range(3):
        for big, mid in product(combinations(pool[4], t), combinations(pool[3], 10-2*t)):
            top = big + mid
            d = [4 - sum(w >> h & 1 for w in top) for h in H]
            if min(d) < 0 or max(d) > t+1:
                continue
            low = [w for w in pool[2] if all(d[h] for h in H if w >> h & 1)]
            for small in combinations_with_replacement(low, t+1):
                if any(d[h] != sum(w >> h & 1 for w in small) for h in H):
                    continue
                words = tuple(sorted(top + small))
                if any(sum((w >> i & 1) * (w >> j & 1) for w in words) > 2
                       for i, j in PAIRS):
                    continue
                if all(words <= tuple(sorted(g[w] for w in words)) for g in IMAGE):
                    yield words


def placements(words):
    # Z is a union of paths. With two degree-two points there are two cases,
    # according as the two internal points are consecutive or not.
    ends = tuple(i for i in Z if words[i].bit_count() == 3)
    inner = tuple(i for i in Z if words[i].bit_count() == 4)
    def matching(left):
        if not left:
            yield ()
            return
        i = left[0]
        for j in left[1:]:
            if (words[i] & words[j]).bit_count() < 2:
                for e in matching(tuple(x for x in left[1:] if x != j)):
                    yield ((i, j),) + e

    def paths(mids, left):
        if not mids:
            yield from matching(left)
            return
        u = mids[0]
        for i, j in combinations(left, 2):
            if any((words[u] & words[v]).bit_count() > 1 for v in (i, j)):
                continue
            for e in paths(mids[1:], tuple(x for x in left if x not in (i, j))):
                yield ((u, i), (u, j)) + e

    yield from paths(inner, ends)
    if len(inner) == 2:
        u, v = inner
        for i, j in permutations(ends, 2):
            if (words[u] & words[i]).bit_count() > 1 or (words[v] & words[j]).bit_count() > 1:
                continue
            for e in matching(tuple(x for x in ends if x not in (i, j))):
                yield ((u, i), (u, v), (v, j)) + e


def row_masks(n, edges):
    a = [0]*n
    for i, j in edges:
        check(i != j and not (a[i] >> j & 1))
        a[i] |= 1 << j
        a[j] |= 1 << i
    return tuple(a)


def under_quota(a):
    return all((a[i] & a[j]).bit_count() + (a[i] >> j & 1) <= 2
               for i, j in combinations(range(len(a)), 2))


def forests():
    counts = Counter()
    for words in word_sets():
        t = sum(w.bit_count() == 4 for w in words)
        counts["words", t] += 1
        actions = [g for g in IMAGE if tuple(sorted(g[w] for w in words)) == words]
        def key(g, edges):
            # Every word at an endpoint has size >= 3 and is unique.
            return tuple(sorted(tuple(sorted((g[words[i]], g[words[j]]))) for i, j in edges))
        hz = tuple((i, j+8) for i in H for j in Z if words[j] >> i & 1)
        for edges in placements(words):
            check(len(edges) == 5)
            a = row_masks(19, hz + tuple((8+i, 8+j) for i, j in edges))
            if not under_quota(a):
                continue
            counts["labelled", t] += 1
            if key(IMAGE[0], edges) == min(key(g, edges) for g in actions):
                counts["kept", t] += 1
                yield a
    check([counts["words", i] for i in range(3)] == [11, 33, 19])
    check([counts["labelled", i] for i in range(3)] == [2693, 785, 43])
    check(sum(counts["kept", i] for i in range(3)) == 2433)


def matrices(rows, blocks, bases):
    edges = [(i, 8+j) for i in H for j in H if rows[i] >> j & 1]
    edges.extend((j, 16+i) for i in H for j in range(16)
                 if (blocks[i-1] | blocks[i]) >> j & 1)
    s = row_masks(35, edges)
    check(all(x.bit_count() == 6 for x in s[:16]) and under_quota(s))
    for a in bases:
        yield s[:16] + tuple(s[16+i] | (v << 16) for i, v in enumerate(a))


if __name__ == "__main__":
    base = list(forests())
    print("Z arrangements:", len(base))
    for name, rows, blocks in list(mixed()) + list(pure()):
        print(name, rows, sum(1 for _ in matrices(rows, blocks, base)))
