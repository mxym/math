#!/usr/bin/env python3
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import product
from random import Random

rng = Random(320517)

def balance_reach(g, stack, c):
    balance = Counter(stack)
    alive = {a for (a, _), v in zip(g, c) if v}
    reach = set(stack)
    for (a, u), v in zip(g, c):
        balance[a] -= v
        for b in u:
            balance[b] += v
    if any(balance.values()):
        return False
    while True:
        old = reach.copy()
        for (a, u), v in zip(g, c):
            if v and a in reach:
                reach.update(u)
        if old == reach:
            return alive <= reach

def phase_rule(g, a, suffix_set, status, descending=False):
    for r in (range(len(g)-1, -1, -1) if descending else range(len(g))):
        s, u = g[r]
        if a != s or not status[r]:
            continue
        active = [q for q in range(len(g)) if status[q] and (r != q or status[q] == 2)]
        reach = set(u) | set(suffix_set)
        while True:
            old = reach.copy()
            for q in active:
                if g[q][0] in reach:
                    reach.update(g[q][1])
            if reach == old:
                break
        if all(g[q][0] in reach for q in active):
            return r
    return None

def greed(g, stack, c, rev=False):
    stack = tuple(stack)
    c = list(c)
    out = []
    phases = 1
    while stack:
        status = [min(2, v) for v in c]
        r = phase_rule(g, stack[0], set(stack[1:]), status, rev)
        assert r is not None
        c[r] -= 1
        stack = g[r][1] + stack[1:]
        assert balance_reach(g, stack, c)
        phases += status[r] != min(2, c[r])
        out.append(r)
    assert not any(c) and phases <= 2*len(g) + 1
    return tuple(out), phases

def words(g, stack, n):
    if not stack:
        yield ()
        return
    if len(stack) > n:
        return
    for r, (a, u) in enumerate(g):
        if a == stack[0]:
            for w in words(g, u + stack[1:], n-1):
                yield (r,) + w

def exact_c(g, w):
    return tuple(w.count(r) for r in range(len(g)))

def main():
    classes = greedy_steps = observations = ambiguity_horizons = 0
    panels = 90
    for k in range(panels):
        a = 1 + k % 3
        g = [(s, ()) for s in range(a)]
        g += [(rng.randrange(a), tuple(rng.randrange(a) for _ in range(rng.randrange(4))))
              for _ in range(5-a)]
        rng.shuffle(g)
        groups = defaultdict(list)
        for w in words(g, (0,), 9):
            groups[exact_c(g, w)].append(w)
        classes += len(groups)
        for c, ws in groups.items():
            lo, p = greed(g, (0,), c)
            hi, q = greed(g, (0,), c, True)
            assert (lo, hi) == (min(ws), max(ws))
            greedy_steps += p + q
        for _ in range(6):
            wts = [rng.randrange(-7, 8) for r in g]
            naïve = defaultdict(list)
            tight = defaultdict(list)
            for c, ws in groups.items():
                key = (sum(c), sum(u*v for u,v in zip(c,wts)))
                naïve[key].extend(ws)
                tight[key].extend((min(ws), max(ws)))
            assert naïve.keys() == tight.keys()
            for key in naïve:
                assert (min(naïve[key]), max(naïve[key])) == (min(tight[key]), max(tight[key]))
                observations += 1
            times = [n for (n,w), ws in naïve.items() if len(ws)>1]
            compressed_times = [n for (n,w), ws in tight.items() if min(ws)!=max(ws)]
            assert min(times, default=None) == min(compressed_times, default=None)
            ambiguity_horizons += bool(times)
    checks = reachable = 0
    for _ in range(18):
        g = tuple([(0, ()), (1, ())] + [(rng.randrange(2), tuple(rng.randrange(2)
                   for _ in range(rng.randrange(4)))) for _ in range(3)])
        @lru_cache(None)
        def explicit(stack, c):
            if not stack:
                return not any(c)
            if not any(c) or len(stack)>sum(c):
                return False
            for r,(a,u) in enumerate(g):
                if a==stack[0] and c[r]:
                    d = list(c); d[r] -= 1
                    if explicit(u+stack[1:],tuple(d)):
                        return True
            return False
        for n in range(4):
            for stack in product(range(2), repeat=n):
                for c in product(range(3), repeat=len(g)):
                    expected = explicit(stack,c)
                    assert expected == balance_reach(g,stack,c)
                    checks += 1; reachable += expected
    print("grammars / exact count classes / greedy status lengths / observed fibres / finite earliest ambiguities:",
          panels, classes, greedy_steps, observations, ambiguity_horizons)
    print("arbitrary pending-stack feasibility tests / feasible:", checks, reachable)

if __name__ == "__main__":
    main()
