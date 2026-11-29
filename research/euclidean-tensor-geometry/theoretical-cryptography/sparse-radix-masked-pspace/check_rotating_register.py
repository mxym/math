#!/usr/bin/env python3
"""Independent direct coefficients and rotating bounded-tape checks."""
from collections import defaultdict
from random import Random
I = ("init",)
E = ("end",)
ACCEPT, REJECT = "A", "R"


def reference(s, transitions, start, head, tape):
    # Ordinary tape interpretation; no carries or formal series here.
    a = [(tape >> j) & 1 for j in range(s)]
    q, h = start, head
    seen = set()
    front, elapsed, steps = 0, 1, 0
    while q not in (ACCEPT, REJECT):
        key = q, h, tuple(a)
        if key in seen:
            return None, steps
        seen.add(key)
        nxt, move, w = transitions[q, h, a[h]]
        elapsed += (h - front) % s + 1
        front = (h + 1) % s
        a[h] = w
        q, h = nxt, (h + move) % s
        steps += 1
    return (elapsed + s + 1 if q == ACCEPT else None), steps


def compile_series(s, transitions, start, head, tape):
    edges = defaultdict(list)
    states = sorted({key[0] for key in transitions})
    mask = 1 << s

    def rename(q, h, j):
        if q == ACCEPT:
            return ("drain", 0)
        if q == REJECT:
            return ("reject",)
        return q, h, j

    edges[I].append((2 * tape + 2, rename(start, head, 0)))
    for q in states:
        for h in range(s):
            for j in range(s):
                for r in (0, 1):
                    nxt, move, w = transitions[q, h, r] if j == h else (q, 0, r)
                    target = rename(nxt, (h + move) % s, (j + 1) % s)
                    edges[q, h, j].append((mask * w + 2 - r, target))
    for k in range(s):
        for r in (0, 1):
            edges["drain", k].append((2 - r, ("drain", k + 1)))
    edges["drain", s].append((0, E))
    edges[E].append((0, E))
    assert max(map(len, edges.values())) <= 2
    return edges


def coefficient_function(s, edges):
    def constant(q):
        return int(q in {E, ("drain", s)})

    def coeff(q, n):
        while n > 0:
            branches = [(dst, (n - a) // 2) for a, dst in edges.get(q, ())
                        if a <= n and (n - a) % 2 == 0]
            assert len(branches) <= 1
            if not branches:
                return 0
            q, n = branches[0]
        return constant(q) if n == 0 else 0

    def read(length):
        return coeff(I, (1 << length) - 2)  # [t**(2**length-1)] t*F_init
    return read


def walk(s, edges, stop):
    q, x = I, 1
    seen = set()
    for l in range(1, stop + 1):
        if (q, x) in seen:
            return None
        seen.add((q, x))
        outs = [(dst, (x + a) // 2) for a, dst in edges.get(q, ()) if (x + a) % 2]
        assert len(outs) <= 1
        if not outs:
            return None
        q, x = outs[0]
        assert 0 <= x <= 1 << s
        if q == E:
            assert x == 0
            return l
        assert x > 0
    raise AssertionError("fixture bound was not sufficient")


def binary_counter(s):
    trans = {}
    for h in range(s):
        trans[0, h, 1] = (0, 1, 0) if h + 1 < s else (ACCEPT, 0, 0)
        trans[0, h, 0] = (1, -1, 1) if h else (0, 0, 1)
        for r in (0, 1):
            trans[1, h, r] = (1, -1, r) if h else (0, 0, r)
    return trans


def main():
    rng = Random(84821731)
    cases = accepts = raw = counters = longest = 0
    for s in (1, 2, 3, 4):
        for states in (1, 2, 3):
            for _ in range(42):
                t = {}
                for q in range(states):
                    for h in range(s):
                        for r in (0, 1):
                            t[q, h, r] = (rng.choice(list(range(states)) + [ACCEPT, REJECT]),
                                          rng.randrange(-1, 2), rng.randrange(2))
                head, init = rng.randrange(s), rng.randrange(1 << s)
                expected, steps = reference(s, t, 0, head, init)
                es = compile_series(s, t, 0, head, init)
                assert walk(s, es, 3 + s * (states * s * (1 << s) + 1)) == expected
                fc = coefficient_function(s, es)
                for l in range(1, max(22, (expected or 0) + 3, steps * s + s + 4)):
                    assert fc(l) == int(l == expected)
                    raw += 1
                cases += 1
                accepts += expected is not None
    for s in range(1, 9):
        t = binary_counter(s)
        expected, steps = reference(s, t, 0, 0, 0)
        assert steps >= 1 << s
        assert expected is not None
        es = compile_series(s, t, 0, 0, 0)
        assert walk(s, es, expected + 2) == expected
        fc = coefficient_function(s, es)
        for l in {1, 2, expected // 2, expected - 1, expected, expected + 1, expected + 3}:
            assert fc(l) == int(l == expected)
            raw += 1
        longest = max(longest, expected)
        counters += 1
    print("Rotating-register fixtures / accepts / direct coefficient checks / binary counters / longest address:",
          cases, accepts, raw, counters, longest)


if __name__ == "__main__":
    main()
