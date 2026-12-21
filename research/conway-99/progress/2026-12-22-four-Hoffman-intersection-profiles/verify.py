"""Standard-library verifier for fifteen impossible four-coclique profiles."""
from itertools import combinations, permutations, product
from functools import cache
from pathlib import Path
import json

PAIRS = tuple(s for s in range(16) if s.bit_count() == 2)
TRIPLES = tuple(s for s in range(16) if s.bit_count() == 3)
MAPS = tuple(tuple(sum(1 << p[i] for i in range(4) if s >> i & 1)
                  for s in range(16))
             for p in permutations(range(4)))


def cells(raw):
    return [sum((-1) ** ((t ^ s).bit_count()) * raw[t]
                for t in range(16) if s & t == s) for s in range(16)]


def canonical(raw):
    return min(tuple(raw[i] for i in p) for p in MAPS)


def profiles():
    result = set()
    for edges in product((1,8), repeat=6):
        raw = [99] + [22 if s.bit_count() == 1 else 0 for s in range(1,16)]
        for s,v in zip(PAIRS, edges):
            raw[s] = v
        ts = [(3,4) if all(raw[p] == 8 for p in PAIRS if p & t == p)
              else (0,1) for t in TRIPLES]
        for triples in product(*ts):
            for s,v in zip(TRIPLES, triples):
                raw[s] = v
            for q in range(1+min(triples)):
                raw[15] = q
                if min(cells(raw)) >= 0:
                    result.add(canonical(raw))
    return result


@cache
def pairs_off(masks, zeros):
    if not masks:
        return zeros >= 0 and zeros % 2 == 0
    a,*tail = masks
    rest = tuple(tail)
    if zeros and pairs_off(rest, zeros - 1):
        return True
    return any(not (a&b) and pairs_off(rest[:i]+rest[i+1:], zeros)
               for i,b in enumerate(rest) if i == 0 or rest[i-1] != b)


def columns(a, n):
    # Match certificate deck order, but obtain its column supports directly
    # from the exact incidence conditions.
    nz = sorted((b for b in range(1,16) if not (a&b) and n[b]),
                key=lambda b: -b.bit_count())
    demand = [0 if a >> i & 1 else 4 for i in range(4)]
    d = [0]*16

    def descend(i, residual, remaining):
        if i == len(nz):
            if not any(residual) and remaining <= n[0] - (a == 0):
                d[0] = remaining
                if pairs_off(tuple(b for b in range(1,16) for _ in range(d[b])),
                             remaining):
                    yield d[:]
            return
        b = nz[i]
        bits = [j for j in range(4) if b >> j & 1]
        for v in range(1 + min([remaining,n[b]] + [residual[j] for j in bits])):
            d[b] = v
            yield from descend(i+1, tuple(w-v if j in bits else w
                                          for j,w in enumerate(residual)), remaining-v)
        d[b] = 0

    yield from descend(0, demand, 14)


def verify(raw, multipliers):
    n = cells(raw)
    live = [i for i,v in enumerate(n) if v]
    different = list(combinations(live,2))
    it = iter(multipliers)
    count = {a:next(it) for a in live}
    edge_symmetry = {(a,b):next(it) for a,b in different if not (a&b)}
    common = {(a,b):next(it) for a,b in different}
    same = {a:next(it) for a in live}
    assert list(it) == []
    # Double both sides to avoid halves on edges internal to the zero class.
    value = 2*sum(count[a]*n[a] + same[a]*n[a]*(n[a]-1) for a in live)
    value += 4*sum(common[a,b]*n[a]*n[b] for a,b in different)
    assert value < 0
    nc = 0
    for a in live:
        for d in columns(a,n):
            val = 2*count[a] + same[a]*d[a]
            for b,x in enumerate(d):
                if not x:
                    continue
                val += same[b]*x*(x-1)
                if a < b:
                    val += 2*x*(edge_symmetry[a,b]+common[a,b])
                if b < a:
                    val -= 2*x*edge_symmetry[b,a]
            val += sum(2*common[b,c]*d[b]*d[c] for b,c in different if d[b]*d[c])
            assert val >= 0, (raw,a,d,val)
            nc += 1
    return nc, value


def main():
    full = profiles()
    assert len(full) == 77
    certs = json.loads(Path(__file__).with_name('farkas.json').read_text())
    proved = set()
    for rec in certs:
        raw, coeff = rec[:16], rec[16]
        case = canonical(raw)
        assert case in full and case not in proved
        proved.add(case)
        nc,v = verify(raw,coeff)
        print(tuple(raw[i] for i in PAIRS), tuple(raw[i] for i in TRIPLES), raw[15], nc, v)
    assert len(proved) == 15
    assert sum(all(d[p] == 8 for p in PAIRS) for d in proved) == 4
    print('Exactly 15 distinct certificates verified among 77 candidate profiles.')

if __name__ == '__main__':
    main()
