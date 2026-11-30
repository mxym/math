#!/usr/bin/env python3
"""Exact literal replay of the unary-call state compression."""

from functools import lru_cache

rows = "1RC1RH_1RG1RD_0LD0RC_1LE0RD_0LF1RB_1LF1LA_0RF1RZ_0LE0RH".split("_")
table = {(chr(65 + i), j): row[3*j:3*j+3]
         for i, row in enumerate(rows) for j in range(2)}
expanded = dict(table)
expanded.update({("A", 1): "1RG", ("G", 0): "0LE", ("G", 1): "0RH",
                 ("H", 0): "0LE", ("H", 1): "0RG"})

def run(tab, state, head, tape, steps):
    tape = set(tape)
    for i in range(steps):
        assert state != "Z", (i, state)
        w, d, state = tab[state, int(head in tape)]
        if w == "1":
            tape.add(head)
        else:
            tape.discard(head)
        head += 1 if d == "R" else -1
    return state, head, tape

def bank(p, m, h=0):
    return set(range(h-p-m, h-p))

@lru_cache(maxsize=None)
def macro(p, m):
    if p == 0:
        return m+1, 3
    u, cost = 1, m*(2*p+3)+2
    for _ in range(m+1):
        u, dt = macro(p-1, u)
        cost += dt
    return u, cost

def check():
    cases = 0
    for p in range(4):
        for m in range(1, 8):
            out, steps = macro(p, m)
            for suffix in ((), (1,), (2,), (1,2,4), (3,4,6), (2,5,7)):
                inp = bank(p, m) | set(suffix)
                expect = ("D", 1, bank(p, out, 1) | set(suffix))
                assert run(table, "D", 0, inp, steps) == expect, (p,m,suffix)
                assert run(expanded, "D", 0, inp, steps) == expect, (p,m,suffix)
                cases += 1
    for n in range(7):
        count = 4*2**n-3
        clock = 10 + 128*(4**n-1)//3 - 80*(2**n-1) + 3*n
        assert run(table, "B", 0, set(), clock) == ("D", 2+n, bank(2,count,2+n))
    print(f"PASS: {cases} prepared cases under each compiler and 7 blank checkpoints")

if __name__ == "__main__":
    check()
