"""Scalar independent checker for the odd-ticket finite feedback theorem."""

T = ("1RB1RD", "1LF0RB", "0LE1RA", "1LC0RD", "1LH1LG", "0LE0LG", "1RC1RB", "1LE1RZ")

def go(q, head, marks, moves):
    marks = set(marks)
    for _ in range(moves):
        assert q != "Z"
        j = 3 * (head in marks)
        w, d, q = T[ord(q) - ord("A")][j:j + 3]
        if w == "1":
            marks.add(head)
        else:
            marks.discard(head)
        head += 1 if d == "R" else -1
    return q, head, marks

def bank(b, L):
    return {b - 3, b - 2} | set(range(b, b + L))

c = 0
for b in (-42, 1, 36):
    for L in range(1, 76):
        j = L // 2
        if L % 2:
            W = 3 * j + 3
            N = 6 * j * j + 23 * j + 17
            B = b + L + 1 - W
            assert go("A", b - 1, bank(b, L), N) == ("A", B - 1, bank(B, W))
        else:
            N = 2 * L + 3
            tail = set(range(b - 3, b + L - 1)) | {b + L}
            assert go("A", b - 1, bank(b, L), N) == ("Z", b, tail)
        c += 1

for d in (-13, 0, 17):
    for p in range(1, 27, 2):
        for m in range(1, 9):
            for a in (0, 1, 6):
                x = d - p - m
                bank0 = set(range(x - a - 1, x - 1)) | set(range(x, d - p))
                tail = {d, d + 1, d + 4, d + 7}
                if p >= 3:
                    y = d - m
                    B = set(range(x - a - 1, x + 2)) | set(range(y, d)) | tail
                    assert go("C", d - 1, bank0 | tail, (2 * p + 3) * m) == ("C", y - 1, B)
                else:
                    y = d - m + 1
                    B = set(range(x - a - 1, x + 1)) | set(range(y, d)) | tail
                    assert go("C", d - 1, bank0 | tail, 5 * m - 1) == ("A", y - 1, B)
                c += 1

for initial in (1, 2, 3, 5, 6, 13, 29, 61):
    b, L, ticks, loops = 0, initial, 0, 0
    while L % 2:
        j = L // 2
        ticks += 6 * j * j + 23 * j + 17
        W = 3 * j + 3
        b += L + 1 - W
        L = W
        loops += 1
    ticks += 2 * L + 3
    T0 = initial + 3
    v = (T0 & -T0).bit_length() - 1
    assert loops == v
    q, h, S = go("A", -1, bank(0, initial), ticks)
    assert (q, h, len(S)) == ("Z", b, 3 ** v * (T0 >> v))
    c += 1
for t, b, L in ((8, 1, 1), (25, 0, 3), (71, -2, 6)):
    assert go("A", 0, set(), t) == ("A", b - 1, bank(b, L))
assert go("A", 0, set(), 86) == ("Z", -2, set(range(-5, 3)) | {4})
print("PASS", c, "native halt=86 score=9")
