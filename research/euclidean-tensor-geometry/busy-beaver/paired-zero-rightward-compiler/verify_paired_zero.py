#!/usr/bin/env python3
"""Exact literal replay of the paired-zero compiler; no third-party packages."""
TABLE = (
    "1RE1RB", "1LE0RB", "0LE1RZ", "1LH0RD",
    "0LF1RD", "1LF1LA", "0RH0LC", "0RG1RH",
)

def run(q, h, tape, ticks, direction=1):
    tape = set(tape)
    max_read = None
    for i in range(ticks):
        if q == "Z":
            raise AssertionError(("early halt", i, h, sorted(tape)))
        if max_read is None or direction * h > max_read:
            max_read = direction * h
        row = TABLE[ord(q) - ord("A")]
        bit = int(h in tape)
        w, d, q = row[3 * bit:3 * bit + 3]
        if w == "1":
            tape.add(h)
        else:
            tape.discard(h)
        h += direction * (1 if d == "R" else -1)
    return q, h, tape, max_read

def bits(a, b):
    """Integer interval with both endpoints included."""
    return set(range(a, b + 1))

def macro(p, m, ceiling=120000):
    if p == 1:
        return m + 1, 7
    z, t = 2, (2 * p + 1) * m + 5
    for _ in range(m):
        a = macro(p - 2, z, ceiling)
        if a is None:
            return
        z, u = a
        t += u
        if t > ceiling:
            return
    return z, t

def main():
    raw = complete = cold = 0
    for p in range(1, 34, 2):
        for m in range(1, 20):
            for h in (-18, 0, 23):
                x = h - p - m
                bank = bits(x, h - p - 1)
                for tail in (set(), {h + 1}, {h + 1, h + 2, h + 3, h + 7}):
                    before = bank | {h} | tail
                    if p == 1:
                        t, u, after = 7, h + 1, bank | {h - 1} | tail
                    else:
                        t, u, after = (2 * p + 1) * m + 3, h - m - 1, (
                            {x - 1, x} | bits(h - m - 1, h - 2) | tail
                        )
                    assert run("G", h, before, t) == ("G", u, after, h)
                    assert run("G", -h, {-i for i in before}, t, -1) == (
                        "G", -u, {-i for i in after}, h
                    )
                    raw += 2
    for p in (1, 3, 5, 7, 9):
        for m in range(1, 12):
            model = macro(p, m)
            if model is None:
                continue
            M, t = model
            start = bits(-m - p, -p - 1) | {0}
            result = bits(1 - M - p, -p)
            for tail in (set(), {1, 2, 3, 6, 17}, {2, 4, 5, 8}):
                assert run("G", 0, start | tail, t) == ("G", 1, result | tail, 0)
                complete += 1
    for q, t, h, s in (
        ("A", 9, 3, {-1, 0, 1}), ("G", 0, 0, set()), ("H", 1, 1, set())
    ):
        assert run(q, 0, set(), t)[:3] == ("G", h, s)
        assert run(q, 0, set(), t + 200)[:3] == ("G", h + 200, s)
        cold += 1
    for q, t, h, s in (
        ("B", 2, -2, {0}), ("C", 2, -2, set()), ("D", 5, -3, set()),
        ("E", 1, -1, set()), ("F", 0, 0, set())
    ):
        assert run(q, 0, set(), t)[:3] == ("F", h, s)
        assert run(q, 0, set(), t + 100)[:3] == ("F", h - 100, s | bits(h - 99, h))
        cold += 1
    print(f"PASS raw/reflected={raw} complete={complete} cold={cold}")

if __name__ == "__main__":
    main()
