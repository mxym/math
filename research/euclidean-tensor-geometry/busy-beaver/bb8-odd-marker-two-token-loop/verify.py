"""Native finite films and exact affine/polynomial instances for the tagged generator.

Usage: python3 verify.py [machine.txt]. No dependencies, giant run or search.
"""
from itertools import product
from pathlib import Path
import sys

rows = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("machine.txt")).read_text().strip().split("_")
assert len(rows) == 8 and all(len(r) == 6 for r in rows)
rules = {(q, b): (int(r[i]), 1 if r[i + 1] == "R" else -1, r[i + 2])
         for q, r in zip("ABCDEFGH", rows) for b, i in enumerate((0, 3))}
assert rules["C", 1] == (1, 1, "Z")
P = "1100"
ones = lambda n: "1" * n
zeros = lambda n: "0" * n

def put(w, h=0):
    return {h + i for i, b in enumerate(w) if b == "1"}

def run(a, q, h, t, frame=None):
    for _ in range(t):
        assert q != "Z"
        if frame is not None:
            assert frame[0] <= h <= frame[1], (q, h, frame)
        w, d, q = rules[q, int(h in a)]
        (a.add if w else a.discard)(h)
        h += d
    return q, h

def raw(w, t, v, h, frame=None):
    a = put(w, 1)
    assert run(a, "E", 0, t, frame) == ("E", h), (w[:50], t, h)
    assert a == put(v, h + 1), (w[:50], v[:50], t)

films = [
    ("E", 1, "001", 6, "A", 3, "111"),
    ("A", 1, "1000", 6, "F", -1, "1100"),
    ("A", 1, "1001", 6, "E", -1, "1100"),
    ("F", 0, "0111", 4, "A", 4, "1001"),
    ("F", 3, "101010", 10, "F", -1, "101100"),
    ("F", 2, "00010", 7, "E", 1, "00100"),
    ("F", 1, "0011000", 7, "F", 0, "0100100"),
    ("F", 4, "1011010", 11, "F", -1, "1011100"),
    ("F", 1, "0110", 8, "F", -1, "1001"),
]
for q, i, w, t, z, j, v in films:
    a = put(w)
    assert run(a, q, i, t, (0, len(w) - 1)) == (z, j)
    assert a == put(v)
for j, cost in [(0, 11149), (1, 19275)]:
    p = 54*j + 163
    prefix = "100" + "01"*(2*j+1) + P + "11100" + P
    head = len(prefix) - (p + 6)
    for T in ("", "01", P+"101101", "11100100"):
        raw(prefix + T, cost, ones(p) + zeros(6) + T, head, (head, len(prefix)))

a, q, h, time = set(), "A", 0, 0
milestones = [
    (106, -10, ones(7) + zeros(5) + "1"),
    (452, -14, "10011100" + P*4 + "01"),
    (512, -20, ones(10) + zeros(4) + P*4 + "01"),
    (1486, -54, ones(46) + zeros(6) + P*3 + "01"),
]
for tick, head, word in milestones:
    q, h = run(a, q, h, tick - time)
    assert (q, h, a) == ("E", head, put(word, head + 1))
    time = tick

checks = 0
TAGS = ("00", "001101010", "101101001")
for k, p, T in product(range(5), range(15, 20), TAGS):
    t = (4*k+8)*p - 4*k*k + 20*k + 54
    raw(ones(p) + zeros(2*k+4) + "11" + T, t,
        "100" + P*k + ones(p+5-2*k) + "00" + T, -4)
    checks += 1
for j, margin, T, g in product(range(5), range(1, 7), TAGS, (2, 4)):
    b = j + margin
    t = (8*j+28)*b - 4*j*j + 18*j + 121
    if g == 4:
        t += 8*b + 28 - 8*j
    raw(ones(2*b+1) + zeros(2*j+4) + "1" + zeros(g) + "11" + T, t,
        "100" + "01"*(2*j+1) + P*((g-2)//2) + ones(2*b+10-2*j-g) + "00" + T, -5)
    checks += 1
for j, margin in product(range(6), range(1, 9)):
    b = j + margin
    raw(ones(2*b+1) + zeros(2*j+5) + "1", 4*b*b + 60*b + 130 - 20*j,
        "100" + P*j + "11100" + P*(b-j+1) + "01", -4)
    raw(ones(2*b+1) + zeros(2*j+4) + "1000001", 4*b*b + 80*b + 217 - 34*j,
        "100" + "01"*(2*j+1) + P + "11100" + P*(b+1-j) + "01", -5)
    p = 2*b
    raw(ones(p) + zeros(2*j+5) + "1", p*p + 28*p + 111 - 14*j,
        "100" + "01"*(2*j+2) + P*(b+1-j) + "01", -5)
    checks += 3
for r, w, T in product(range(1, 9), range(1, 6), ("00", "000001", "0101100")):
    k = w - 1
    t = 6*r*r + 25*r + 14 + k*(20+6*r) + 3*k*(k-1)
    raw("100" + "01"*r + ones(w) + T, t, ones(1+3*r+3*w) + "00" + T, -r - 2*w)
    checks += 1
print(f"PASS: 9 microfilms, 8 framed terminal calls, 4 true cold checkpoints, {checks} parameter checks.")
