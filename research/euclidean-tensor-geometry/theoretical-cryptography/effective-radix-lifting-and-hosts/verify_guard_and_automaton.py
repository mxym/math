#!/usr/bin/env python3
"""Exhaustive small witnesses and independent Horner versus carry-DFA lists."""
from collections import defaultdict
from functools import lru_cache
from itertools import product


def evaluate(a, b):
    value = 0
    for c in reversed(a):
        value = value*b + c
    return value


def guard(y, x):
    return not all(y) and sum(x) % 3 == sum(y) % 3 and (not y or x[-1] == y[0])


def code(b, y, x):
    word = []
    for bit in x:
        word.extend((b, 0) if bit else (0, 1))
    return tuple(word) + y + (1,)


def parse(b, word):
    if len(word) < 5 or (len(word)-5) % 3 or word[-1] != 1:
        return None
    n = (len(word)-5)//3
    t = n + 2
    y, x = word[2*t:-1], []
    if any(bit not in (0, 1) for bit in y):
        return None
    for j in range(t):
        pair = word[2*j:2*j+2]
        if pair == (0, 1):
            x.append(0)
        elif pair == (b, 0):
            x.append(1)
        else:
            return None
    x = tuple(x)
    return (y, x) if guard(y, x) else None


guards = raw_words = accepted = 0
for b in (2, 3, 4, 5):
    encoding = set()
    for n in range(5):
        for y in product((0, 1), repeat=n):
            t = n+2
            N = b**(2*t) * (b**n + sum(a*b**j for j, a in enumerate(y)))
            N += sum(b**(2*j+1) for j in range(t))
            assert N not in encoding
            encoding.add(N)
            words = set()
            accepted_witnesses = []
            for x in product((0, 1), repeat=t):
                word = code(b, y, x)
                assert evaluate(word, b) == N and word[-1] == 1
                assert len(word) == n + 2*t + 1 and set(word) <= {0, 1, b}
                expect = guard(y, x)
                assert parse(b, word) == ((y, x) if expect else None)
                if expect:
                    accepted_witnesses.append(x)
                words.add(word)
            assert len(words) == 2**t
            # An independent reference count: fix the last bit for n>0
            # and sum binomial layers among the remaining t-1 bits.
            from math import comb
            target = sum(y) % 3
            want = 0 if all(y) else sum(comb(t-1, j) for j in range(t)
                                        if (j+y[0]) % 3 == target)
            assert len(accepted_witnesses) == want
            canonical = code(b, y, (0,)*t)
            assert parse(b, canonical[:-1]+(0,)) is None
            assert parse(b, (1, 1)+canonical[2:]) is None
            guards += 1
            raw_words += len(words)
            accepted += want


def digits_of(N, b):
    d = []
    while N:
        N, a = divmod(N, b)
        d.append(a)
    return tuple(d)


def families(N, b, B, mode):
    digits = digits_of(N, b)
    K = B//(b-1)
    tables = []

    def build(D):
        def next_states(j, s, c):
            for a in range(1 if j == D else 0, B+1):
                new_c, rem = divmod(a+c, b)
                if rem == digits[j] and 0 <= new_c <= K:
                    new_s = (0, 0) if mode == 0 else ((s[0]+a) % 3, s[1]^(a == b))
                    yield a, new_s, new_c

        @lru_cache(None)
        def count(j, s, c):
            if j == D+1:
                return int(c == N//b**(D+1) and s in ((0, 0), (1, 1)))
            return sum(count(j+1, ns, nc) for _, ns, nc in next_states(j, s, c))

        def word(rank):
            s, c, a_word = (0, 0), 0, []
            for j in range(D+1):
                for a, ns, nc in next_states(j, s, c):
                    width = count(j+1, ns, nc)
                    if rank >= width:
                        rank -= width
                    else:
                        a_word.append(a)
                        s, c = ns, nc
                        break
                else:
                    raise AssertionError("rank escaped suffix blocks")
            return tuple(a_word)

        return count(0, (0, 0), 0), word

    for D in range(len(digits)):
        tables.append(build(D))
    total = sum(width for width, _ in tables)

    def select(rank):
        if rank < 0:
            return None
        for width, word in tables:
            if rank < width:
                return word(rank)
            rank -= width
        return None

    return total, select


max_N = 35
positions = lifts = short_lifts = empty = 0
for b in (2, 3, 5):
    for B in (b-2, b-1, b, b+1):
        for mode in (0, 1):
            brute = defaultdict(list)
            ell = len(digits_of(max_N, b))
            for d in range(1, ell+1):
                for a in product(range(B+1), repeat=d):
                    if not a[-1]:
                        continue
                    if mode and (sum(a) % 3, a.count(b) % 2) not in ((0, 0), (1, 1)):
                        continue
                    v = evaluate(a, b)
                    if 1 <= v <= max_N:
                        brute[v].append(a)
            for N in range(1, max_N+1):
                count, rank = families(N, b, B, mode)
                wanted = brute[N]
                assert count == len(wanted)
                if B < b:
                    assert count <= 1
                assert [rank(i) for i in range(count)] == wanted
                assert rank(-1) is None and rank(count) is None
                positions += 1
                lifts += count
                empty += count == 0
                short_lifts += sum(len(a) != len(digits_of(N, b)) for a in wanted)

assert short_lifts > 0 and empty > 0
print(f"PASS: {guards} guarded fibres, {raw_words} pair-switch words, {accepted} accepting witnesses")
print(f"PASS: {positions} carry-DFA inputs, {lifts} exact ranks, {short_lifts} short lifts, {empty} empty fibres")
