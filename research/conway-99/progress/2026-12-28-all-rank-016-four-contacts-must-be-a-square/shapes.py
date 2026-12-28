"""Actions on ordered corners within an individual 016 deck."""
from itertools import combinations_with_replacement, permutations, product


def actions(a):
    relabel = []
    rows = [x >> 8 for x in a[:8]]
    cols = list(a[8:])
    reverse = None
    for p in permutations(range(8)):
        t = [sum(1 << p[j] for j in range(8) if row >> j & 1) for row in rows]
        if set(t) == set(rows):
            relabel.append(tuple(rows.index(v) for v in t) + tuple(8 + y for y in p))
        if set(t) == set(cols):
            reverse = tuple(8 + cols.index(v) for v in t) + p
    assert len(relabel) == 8 and reverse is not None
    for h in relabel + [reverse]:
        assert all((a[i] >> j & 1) == (a[h[i]] >> h[j] & 1) for i in range(16) for j in range(16))
    return relabel, reverse


def catalogue(a, shape):
    # ppmm labels. In each row list (0,2), (0,3), (1,2), (1,3).
    pattern = [(1, 0, 0, 1), (1, 1, 0, 1), (1, 1, 1, 1)][shape]
    group, reverse = actions(a)

    def canonical(t):
        return min(tuple(h[x] for x in t) for h in group)

    def counts(t):
        return tuple((a[t[i]] & a[t[i+1]]).bit_count() for i in (0, 2))

    def marked(t):
        return tuple(a[i] >> j & 1 for i in t[:2] for j in t[2:]) == pattern

    raw = [x+y for x in permutations(range(8), 2) for y in permutations(range(8, 16), 2)]
    marks = sorted({canonical(t) for t in raw if marked(t) and (shape or counts(t) == (1, 1))})
    assert len(marks) == [8, 26, 10][shape]

    # Simultaneously permuting the four common labels may also exchange
    # both sign classes. A sign exchange uses one fixed duality per deck.
    maps = []
    for p in permutations(range(4)):
        switch = p[0] >= 2
        if any((p[i] >= 2) != (switch ^ (i >= 2)) for i in range(4)):
            continue
        image = []
        for t in marks:
            u = tuple(reverse[t[j]] if switch else t[j] for j in p)
            if not marked(u):
                break
            image.append(marks.index(canonical(u)))
        else:
            assert sorted(image) == list(range(len(marks)))
            maps.append(image)
    assert len(maps) == [4, 2, 8][shape]
    pairs = set()
    for i, j in combinations_with_replacement(range(len(marks)), 2):
        if any(m + n > 2 + shape for m, n in zip(counts(marks[i]), counts(marks[j]))):
            continue
        pairs.add(min(tuple(sorted((p[i], p[j]))) for p in maps))
    return marks, sorted(pairs)


def jobs(a, classes):
    out = {}
    for kind in classes:
        marks, pairs = catalogue(a, kind)
        for i, j in pairs:
            for e in range(4 if kind == 2 else 3):
                key = f'{kind}-{i}-{j}-{e}'
                out[key] = (*marks[i], *marks[j], kind, e)
    return out
