#!/usr/bin/env python3
"""Exact checkpoints for the seven-state prepared core; no dependencies."""

from itertools import product

TABLE = {
    "A": ("0RE", "1LA"),
    "B": ("0RF", "0LF"),
    "C": ("0LC", "1LA"),
    "E": ("1LC", "1RH"),
    "F": ("0LH", "1RZ"),
    "G": ("0RG", "0LE"),
    "H": ("1RG", "1LB"),
}


def require(condition, witness):
    if not condition:
        raise AssertionError(witness)


def trace(state, head, marks, bound):
    marks = set(marks)
    states = []
    for tick in range(bound + 1):
        states.append((state, head, frozenset(marks)))
        if state == "Z" or tick == bound:
            return states
        w, direction, state = TABLE[state][head in marks]
        (marks.add if w == "1" else marks.discard)(head)
        head += -1 if direction == "L" else 1


def width_bank(q, x, marks):
    require(q == "G" and x in marks, ("positive G", q, x, marks))
    top = max(y for y in marks if y < x)
    base = top
    while base - 1 in marks:
        base -= 1
    return x - top - 1, top - base + 1


def main():
    require(len(TABLE) == 7 and all(inst[2] in TABLE or inst[2] == "Z"
                for row in TABLE.values() for inst in row), "state budget")
    require(TABLE["C"][0] == "0LC" and TABLE["G"][0] == "0RG", "outward sweeps")
    for q, role in (("A", "C"), ("C", "C"), ("E", "C"), ("F", "G"),
                    ("G", "G"), ("H", "G"), ("B", "G")):
        r, x, a = trace(q, 0, set(), 5)[-1]
        require(r == role and all((y > x if role == "C" else y < x) for y in a),
                ("blank", q, r, x, a))

    n = 0
    for p, h, i in product(range(4, 66, 2), (-13, 0, 12), range(16)):
        ext = {h-6-j for j in range(2) if i >> j & 1}
        ext |= {h+p+2+j for j in range(2) if i >> (j+2) & 1}
        z = trace("H", h, ext | {h-4, h+p+1}, 6*p+31)
        milestones = (
            (p+1, "G", p+1, {-4, 0, p+1}),
            (3*p+4, "G", p, {-4, 0, 1, p}),
            (4*p+13, "G", 1, {-4, -2, 1, p-1}),
            (4*p+23, "G", 1, {-4, -2, -1, 0, p-1}),
            (5*p+21, "G", p-1, {-4, -2, -1, 0, p-1}),
            (6*p+29, "B", -5, {-4, -1, 0, p-2}),
            (6*p+30, "F", -4, {-4, -1, 0, p-2}),
            (6*p+31, "Z", -3, {-4, -1, 0, p-2}),
        )
        require(len(z) == 6*p+32, (p, h, i, "halt time"))
        require(all(q in TABLE and h-5 <= x <= h+p+1 for q, x, _ in z[:-1]),
                (p, h, i, "active read interval"))
        for t, q, x, a in milestones:
            require(z[t] == (q, h+x, {h+y for y in a} | ext), (p, h, i, t, z[t]))
        for t, pair in ((p+1, (p, 1)), (3*p+4, (p-2, 2)),
                        (4*p+13, (2, 1)), (5*p+21, (p-2, 3))):
            require(width_bank(*z[t]) == pair, (p, h, i, t, pair))
        h_checks = [(t, x-1 in a) for t, (q, x, a) in enumerate(z) if q == "H" and x in a]
        require([b for _, b in h_checks] == [True, True, False], (p, h, h_checks))
        n += 1
    print(f"PASS: {n} complete translated/exterior seven-state prepared halts")
    print("PASS: seven blank starts sweep forever; no transition uses an eighth state")


if __name__ == "__main__":
    main()
