#!/usr/bin/env python3
"""Exact replay of the prepared width-six/width-four typed halt."""

from itertools import product

TABLE = {
    "A": ("0RE", "1LA"),
    "B": ("0LB", "0RH"),
    "C": ("0LC", "1RF"),
    "D": ("0RG", "0LE"),
    "E": ("1LC", "1RH"),
    "F": ("0LA", "1RZ"),
    "G": ("0RD", "0RB"),
    "H": ("1RD", "1LD"),
}

CHECKPOINTS = (
    (9, "D", 9, {-2, 2, 9}),
    (26, "D", 8, {-2, 2, 3, 8}),
    (57, "D", 3, {-2, 0, 3, 7}),
    (71, "D", 5, {-2, 0, 1, 2, 7}),
    (73, "D", 7, {-2, 0, 1, 2, 7}),
    (88, "C", -2, {-2, -1, 1, 2, 6}),
    (89, "F", -1, {-2, -1, 1, 2, 6}),
    (90, "Z", 0, {-2, -1, 1, 2, 6}),
)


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
        w, d, state = TABLE[state][head in marks]
        (marks.add if w == "1" else marks.discard)(head)
        head += -1 if d == "L" else 1


def width_bank(state, head, marks):
    require(state == "D" and head in marks, ("positive D", state, head, marks))
    top = max(p for p in marks if p < head)
    x = top
    while x - 1 in marks:
        x -= 1
    return head - top - 1, top - x + 1


def verify_blank():
    # The approach is finite. The infinite continuation then follows directly
    # from zero rules, moving one cell outward through an unwritten half-line.
    left = {"A": (2, "C", 0, {1}), "B": (0, "B", 0, set()),
            "C": (0, "C", 0, set()), "E": (1, "C", -1, {0}),
            "F": (3, "C", -1, {0})}
    right = {"D": (0, "D", 0, set()), "G": (0, "G", 0, set()),
             "H": (1, "D", 1, {0})}
    require(TABLE["B"][0] == "0LB" and TABLE["C"][0] == "0LC", "left sweep")
    require(TABLE["D"][0] == "0RG" and TABLE["G"][0] == "0RD", "right sweep")
    for start, (n, q, h, a) in (left | right).items():
        require(trace(start, 0, set(), n)[-1] == (q, h, a), start)
        require(all((p > h if start in left else p < h) for p in a), (start, "virgin"))


def main():
    n = 0
    for h, left, right in product((-14, 0, 17), range(8), range(16)):
        exterior = {h - 4 - j for j in range(3) if (left >> j) & 1}
        exterior |= {h + 10 + j for j in range(4) if (right >> j) & 1}
        a = {h - 2, h, h + 1, h + 9} | exterior
        z = trace("G", h, a, 90)
        require(len(z) == 91 and z[-1][0] == "Z", (h, left, right, "halt"))
        require(all(h - 3 <= p <= h + 9 for _, p, _ in z[:-1]), "read region")
        for tick, q, x, inside in CHECKPOINTS:
            require(z[tick] == (q, h + x, {h + j for j in inside} | exterior), tick)
        for t, certificate in ((9, (6, 1)), (26, (4, 2)), (57, (2, 1)), (73, (4, 3))):
            require(width_bank(*z[t]) == certificate, ("width and bank", t))
        c = [(t, p + 1 in a) for t, (q, p, a) in enumerate(z) if q == "C" and p in a]
        require(c == [(t, False) for t in (16, 31, 42, 60, 78)] + [(88, True)], c)
        b = [(t, p + 1 in a) for t, (q, p, a) in enumerate(z) if q == "B" and p in a]
        require(b == [(1, False), (53, False)], b)
        n += 1
    verify_blank()
    print(f"PASS: {n} prepared replays; width 6 -> width 4 -> width 2 -> clean width 4")
    print("PASS: real 90-step halt, five inside marks; all eight blank starts sweep forever")


if __name__ == "__main__":
    main()
