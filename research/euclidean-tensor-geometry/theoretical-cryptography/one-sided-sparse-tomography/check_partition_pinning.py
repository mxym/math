#!/usr/bin/env python3
"""Exact finite diagnostics for partition-rank cuts and pinned systems."""
from fractions import Fraction as Q
from random import Random


def partitions(n):
    def go(a, top):
        if len(a) == n:
            yield a
        else:
            for v in range(top + 2):
                yield from go(a + (v,), max(v, top))
    yield from go((0,), 0)


def det(rows):
    a = [list(map(Q, row)) for row in rows]
    out = Q(1)
    for j in range(len(a)):
        k = next((i for i in range(j, len(a)) if a[i][j]), None)
        if k is None:
            return 0
        if k != j:
            a[k], a[j] = a[j], a[k]
            out = -out
        piv = a[j][j]
        out *= piv
        for i in range(j + 1, len(a)):
            rat = a[i][j] / piv
            for t in range(j, len(a)):
                a[i][t] -= rat * a[j][t]
    return out


def pinning_rows(d, b, trees, directions):
    rows = []
    for tree in trees:
        for u, v, color in tree:
            row = [0] * (d * (b - 1))
            for local, sign in ((u, 1), (v, -1)):
                if local:
                    for r in range(d):
                        row[(local - 1) * d + r] += sign * directions[color][r]
            rows.append(row)
    return rows


def goes_together(family, labels):
    # A literal BFS in the union of the equality graphs.
    seen = {0}
    todo = [0]
    while todo:
        a = todo.pop()
        for b in range(len(family[0])):
            if b not in seen and any(family[i][a] == family[i][b] for i in labels):
                seen.add(b)
                todo.append(b)
    return len(seen) == len(family[0])


def main():
    part_count = cut_count = dense_classes = 0
    for n in range(2, 8):
        for a in partitions(n):
            part_count += 1
            all_labels = set(a)
            rank = n - len(all_labels)
            if all(a.count(j) >= 2 for j in all_labels):
                assert 2 * rank >= n
                dense_classes += 1
            for mask in range(1, (1 << n) - 1):
                left = {v for i, v in enumerate(a) if mask >> i & 1}
                right = {v for i, v in enumerate(a) if not (mask >> i & 1)}
                al = mask.bit_count()
                rl, rr = al - len(left), n - al - len(right)
                gap = rank - rl - rr
                assert gap == len(left & right)
                assert 0 <= gap <= min(al, n - al)
                cut_count += 1

    rng = Random(20261129)
    pins = collapsed = 0
    for d in range(2, 5):
        for b in range(2, 7):
            for _ in range(7):
                dirs = []
                trees = []
                for r in range(d):
                    trees.append([])
                    order = list(range(b))
                    rng.shuffle(order)
                    B = len(dirs)
                    dirs += [tuple(int(i == r) for i in range(d))] * 2
                    for j in range(1, b):
                        trees[-1].append((order[j], rng.choice(order[:j]), B+rng.randrange(2)))
                H = pinning_rows(d,b,trees,dirs)
                assert abs(det(H)) == 1
                pins += 1
                # Replacing all directions by a single one destroys pinning.
                h = pinning_rows(d,b,trees,[(1,) + (0,)*(d-1)]*len(dirs))
                assert det(h) == 0
                collapsed += 1

    # Triple fibers have partition rank four but every matching has at
    # most two edges. Each chosen class deliberately loses rank under pairing.
    a = (0,0,0,1,1,1)
    assert len(a)-len(set(a)) == 4
    assert sum(a.count(u)//2 for u in set(a)) == 2
    # All three partitions preserve the same total rank, while no
    # individual partition connects their union on the six sites.
    family = [(0,0,0,1,1,1),(0,1,0,0,1,1),(0,1,1,0,1,0)]
    assert all(not goes_together(family, (i,)) for i in range(3))
    assert all(goes_together(family, (i,j)) for i in range(3) for j in range(i+1,3))
    print(f"Partitions / exact cuts / no-singleton classes: {part_count} / {cut_count} / {dense_classes}")
    print(f"Full determinant witnesses / one-direction collapses / triple-block gap: {pins} / {collapsed} / 1")


if __name__ == "__main__":
    main()
