"""Literal eight-state replay for a finite two-tier countdown (standard library)."""
TABLE = "1RZ1RB_1RA1RD_0LG0LD_1LC1RE_0RD0RH_1LF0LD_0RB0RG_1LF0RH"
PROG = {}
for s, row in zip("ABCDEFGH", TABLE.split("_")):
    for b in (0, 1):
        w, d, t = row[3*b:3*b+3]
        PROG[s, b] = int(w), (1 if d == "R" else -1), t


def check(v, msg):
    if not v:
        raise AssertionError(msg)


def run(q, h, marks, n):
    marks = set(marks)
    for i in range(n):
        check(q != "Z", (i, n, "early halt"))
        w, d, q = PROG[q, int(h in marks)]
        if w:
            marks.add(h)
        else:
            marks.discard(h)
        h += d
    return q, h, marks


def interval(h, a, b):
    return set(range(h-a, h+b))


def macro(h, a, b):
    if b == 1:
        return 3, "Z", h+3, interval(h, a, 3), None
    if b == 2:
        last = interval(h, a, 1) | set(range(h+2, h+8))
        return 24, "Z", h+8, last, None
    if b == 3:
        g, c, d, n = h+3-a, 3, a+3, 7*a+31
    else:
        g, c, d = h+a+5, 2*a+7, b-2
        n = (a+2)*(2*a+2*b+3) + 2*a+2*b+9
    return n, "A", g, interval(g, c, d), (c, d)


def score(a, b):
    if b == 1:
        return a+3
    if b % 2 == 0:
        return (a+7) << (b//2-1)
    if b == 3:
        if a % 2:
            return 10 << ((a+1)//2)
        if a == 0:
            return 40
        return 10 << (10*(1 << (a//2-1))-3)
    m = (b-3)//2
    return 10 << ((a+7)*(1 << (m-1))-3)


def primitive(d, c):
    # D at 0 is the rightmost bank cell. An arbitrary distant mark on
    # either side is included to test the untouched exterior.
    S = {-7, -2, -1, 0, 2*d+c+5}
    S.update(2*j for j in range(1, d+1))
    S.update(range(2*d+1, 2*d+c+1))
    F = {-7, -2, -1, 2*d+c+5}
    F.update(2*j-1 for j in range(1, d+2))
    F.update(range(2*d+2, 2*d+c+2))
    return run("D", 0, S, 4*d+2*c+3) == ("D", -1, F)


def main():
    check(run("A", 0, [], 1) == ("Z", 1, {0}), "standard blank")
    primitives = macros = complete = 0
    for d in range(21):
        for c in range(1, 17):
            check(primitive(d, c), ("positive copy", d, c))
            primitives += 1
    for h in (-7, 0, 12):
        for a in range(25):
            for b in range(1, 16):
                n, q, g, F, _ = macro(h, a, b)
                check(run("A", h, interval(h, a, b), n) == (q, g, F),
                      ("single macro", h, a, b))
                macros += 1
    for a in range(9):
        for b in range(1, 10):
            # Only small complete physical runs. Symbolic statements in the
            # proof, not these sample computations, cover unbounded inputs.
            expected = score(a, b)
            if expected > 400:
                continue
            x, y, g, n = a, b, 0, 0
            while True:
                dt, q, g, F, nxt = macro(g, x, y)
                n += dt
                if nxt is None:
                    break
                x, y = nxt
            check(len(F) == expected, ("closed form", a, b))
            check(run("A", 0, interval(0, a, b), n) == ("Z", g, F),
                  ("complete trace", a, b))
            complete += 1
    print("PASS:", primitives, "positive copies,", macros, "whole-tape macros,",
          complete, "complete finite traces; blank halts in one move.")


if __name__ == "__main__":
    main()
