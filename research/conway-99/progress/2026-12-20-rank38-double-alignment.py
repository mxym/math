"""Pure Python 3.10+, no input. Counts labelled last transfers in two-aligned wings."""
from collections import Counter
from itertools import combinations_with_replacement, permutations
from math import factorial

PAIRS = list(combinations_with_replacement(range(6), 2))
INDEX = {p: i for i, p in enumerate(PAIRS)}
S6 = list(permutations(range(6)))


def rows(prefix=(), used=(0,) * 6):
    if len(prefix) == 6:
        yield prefix
        return
    for p, (i, j) in enumerate(PAIRS):
        cap = list(used)
        cap[i] += 1
        cap[j] += 1
        if max(cap) <= 2:
            yield from rows(prefix + (p,), tuple(cap))


def orbit(word):
    O = set()
    for sigma in S6:
        h = [None] * 6
        for i, p in enumerate(word):
            a, b = PAIRS[p]
            h[sigma[i]] = INDEX[tuple(sorted((sigma[a], sigma[b])))]
        O.add(tuple(h))
    return O


def column_splits():
    edges = ((0,1),(2,3),(4,5),(0,2),(1,3),(2,4),(3,5))
    for m in range(1, 32):  # one orientation of every proper cut
        s = tuple(i for i in range(6) if (m >> i) & 1)
        cut = sum(((m >> i) ^ (m >> j)) & 1 for i, j in edges)
        p, r = sum(i < 2 for i in s), sum(i >= 4 for i in s)
        yield s, cut, p - r


def census():
    assert min(c for _, c, _ in column_splits()) == 2
    assert all(h != 0 for _, c, h in column_splits() if c == 2)
    assert {s for s,c,h in column_splits() if c == 3 and h == 0} == {
        (2,), (3,), (0,2,4)}
    seen, stats, coarse, total = set(), Counter(), {}, 0
    for w in rows():
        total += 1
        if w in seen:
            continue
        O = orbit(w)
        assert not (O & seen)
        seen.update(O)
        dest = [PAIRS[p] for p in w]
        mat = [[p.count(j) for j in range(6)] for p in dest]
        def escapes(m):
            return sum(1 for i,pair in enumerate(dest) if (m>>i)&1
                       for j in pair if not (m>>j)&1)
        flow = [escapes(m) for m in range(1,63)]
        bad = 1 in flow
        diag1 = any(mat[i][i] == 1 for i in range(6))
        if diag1:
            assert bad
        row = 'old diagonal' if diag1 else 'further two-cut' if bad else 'passes two-cut'
        connected = 0 not in flow
        doubles = sum(a == b for a,b in dest)
        diag = sum(mat[i][i] > 0 for i in range(6))
        labelled = 1 << (12 - doubles)
        cap = labelled >> diag
        for t in ('all', 'connected' if connected else 'disconnected'):
            for k,v in enumerate((1,len(O),len(O)*labelled,len(O)*cap)):
                stats[row,t,k] += v
        for u in O: coarse[u] = row
    assert total == len(seen) == 202410
    shapes = ('old diagonal','further two-cut','passes two-cut')
    def get(s,t): return tuple(stats[s,t,k] for k in range(4))
    assert sum(get(s,'all')[0] for s in shapes) == 397
    assert sum(get(s,'all')[2] for s in shapes) == factorial(12)
    for s in shapes:
        print(s, 'all', get(s,'all'), 'connected', get(s,'connected'))
    assert get(shapes[0],'all') == (304,168494,414175232,114255628)
    assert get(shapes[1],'all') == (22,11760,13946880,13359360)
    assert get(shapes[2],'all') == (71,22156,50879488,48599853)
    assert get(shapes[1],'connected') == (17,9600,12748800,12748800)
    assert get(shapes[2],'connected') == (42,17700,46149120,46149120)
    for w,name in [((1,7,12,16,19,5),shapes[0]),
                   ((1,11,15,18,20,1),shapes[0]),
                   ((6,11,15,18,20,0),shapes[2])]:
        assert coarse[w] == name

if __name__ == '__main__':
    census()
