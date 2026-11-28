"""Optional exact, low-memory block counter for Tang's pinned 680-dimensional replay.

The source supplies the same disjoint Cartesian products of atoms and their references.
In each coordinate, a bit records whether its component is confusable with some member
of that reference atom. AND across coordinates and sum the zero masks. NumPy is used
only to store 5-coordinate integer offsets (0..16806); all multiplicities use Python int.
"""

def install():
    from shannon import certificates as CT
    import numpy as np
    from itertools import product
    from collections import Counter
    import functools
    from functools import lru_cache

    class _View:

        def __init__(self, fn):
            self.get = fn

        def __getitem__(self, x):
            return self.get(x)

    def ring_init(self, k):
        self.k = k
        self.n = 7 ** k
        X = np.arange(self.n, dtype=np.int32)
        pos = [X // 7 ** j % 7 for j in range(k)]
        self._near = np.stack([sum((7 ** j * ((t + d) % 7) for j, (t, d) in enumerate(zip(pos, ds)))) for ds in product((-1, 0, 1), repeat=k)], axis=1).astype(np.uint16)
        self.NB = _View(lru_cache(650)(lambda i: frozenset(self._near[i].tolist())))
        self.BITS = _View(lru_cache(None)(lambda i: sum((1 << j for j in self._near[i].tolist()))))
    CT.Ring.__init__ = ring_init

    def a2nb(self, w):
        if self._by_first is None:
            by = {}
            for x, y in self.pairs:
                by[x] = by.get(x, 0) | 1 << y
            self._by_first = by
            self._dilated = {}
        a, b = w
        if a not in self._dilated:
            mask = 0
            for i in self.ring._near[a].tolist():
                mask |= self._by_first.get(i, 0)
            self._dilated[a] = mask
        return bool(self._dilated[a] & self.ring.BITS[b])
    CT.A2.in_nbhd = a2nb

    def atomset(x):
        return x.elements if x.width == 1 else x.pairs

    def out(source, reference):
        shapes = {tuple((a.width for a in b)) for b in source + reference}
        assert len(shapes) == 1

        @lru_cache(None)
        def disj(a, b):
            return atomset(a).isdisjoint(atomset(b))
        for i, s in enumerate(source):
            assert all((any((disj(a, b) for a, b in zip(s, t))) for t in source[i + 1:]))

        @lru_cache(None)
        def counts(atom, refs):
            pos = {}
            h = Counter()
            for j, a in enumerate(refs):
                pos[a] = pos.get(a, 0) | 1 << j
            for w in atomset(atom):
                m = 0
                for a, offset in pos.items():
                    if a.in_nbhd(w):
                        m |= offset
                h[m] += 1
            return h
        maps = [tuple((r[i] for r in reference)) for i in range(len(reference[0]))]
        total = 0
        for row in source:
            cur = {(1 << len(reference)) - 1: 1}
            for a, col in zip(row, maps):
                nxt = Counter()
                h = counts(a, col)
                for m, x in cur.items():
                    for n, y in h.items():
                        nxt[m & n] += x * y
                cur = nxt
            total += cur.get(0, 0)
        return total
    CT.count_outside = out
    load_base_original = CT.load_base

    @lru_cache(None)
    def load_base(path=None):
        return load_base_original(path)
    CT.load_base = load_base
    build_original = CT.build
    buildcache = {}

    def build(base, T, exchanges=(), verbose=True):
        key = (id(base), id(T), tuple(exchanges), verbose)
        if key not in buildcache:
            buildcache[key] = build_original(base, T, exchanges, verbose=verbose)
        return buildcache[key]
    CT.build = build
