"""Exact literal replay of the native width-four retained-pair halter."""

TABLE = "1LB1LF_1RD1LH_1LF1RZ_0RG0LE_1LC1RB_0LH1LA_1RC0RD_0LB1LH"


def check(got, expected):
    if got != expected:
        raise AssertionError((got, expected))


def line(a, b):
    return set(range(a, b + 1))


def steps(head, marks, limit, state="D"):
    rows = TABLE.split("_")
    marks = set(marks)
    for t in range(limit + 1):
        yield t, state, head, marks
        if t == limit or state == "Z":
            break
        k = 3 * (head in marks)
        w, d, state = rows[ord(state) - 65][k:k + 3]
        if w == "1":
            marks.add(head)
        else:
            marks.discard(head)
        head += 1 if d == "R" else -1


def end(head, marks, limit):
    for item in steps(head, marks, limit):
        pass
    return item


def warm_tests():
    count = 0
    for h in (-21, 0, 13):
        for m in range(1, 68, 2):
            for tail in (set(), {h + 2, h + 3, h + 7}):
                for p in (0, 2):
                    size = m + (2 if p == 0 else 4)
                    clock = 6 if p == 0 else 4 * m + 16
                    inp = line(h - p - m, h - p - 1) | {h, h + 1} | tail
                    out = line(h + 2 - p - size, h + 1 - p) | tail
                    check(end(h, inp, clock + 0), (clock, "D", h + 2, out))
                    count += 1
                if m == 1:
                    continue
                for right in (set(), {h + 1}):
                    inp = line(h - 4 - m, h - 5) | {h} | tail | right
                    clock = 2 * m * m + 3 * m + 8
                    out = line(h - 2 * m - 5, h - 7) | {h - 3, h - 2, h - 1} | tail | right
                    check(end(h, inp, clock + 10), (clock, "Z", h - 1, out))
                    count += 1
    return count


def native():
    points = {}

    def put(t, state, head, marks):
        if t in points:
            check(points[t], (state, head, marks))
        points[t] = state, head, marks

    def batch(t, h, count, rightmost, tail):
        for i in range(count):
            size = 1 + 4 * i
            put(t, "D", h, line(h - size - 2, h - 3) | line(h, rightmost) | tail)
            t += 4 * size + 16
            put(t, "D", h + 2, line(h - size - 4, h - 1) | line(h + 2, rightmost) | tail)
            h += 2
        return t

    check(batch(28, 0, 3, 5, set()), 136)
    check(batch(178, -8, 6, 3, line(5, 11)), 538)
    put(540, "D", 6, line(-23, 1) | line(6, 11))

    tail = {4, 5} | line(7, 11)
    check(batch(574, -22, 12, 1, tail), 1870)
    bank = line(-49, -1)
    put(1870, "D", 2, bank | tail)
    put(1871, "G", 3, bank | tail)
    put(1872, "C", 4, bank | tail | {3})
    put(1873, "Z", 5, bank | tail | {3})
    for t, state, head, marks in steps(0, set(), 1900):
        if t in points:
            check((state, head, marks), points.pop(t))
    check(points, {})
    check((t, state, head, len(marks)), (1873, "Z", 5, 57))


if __name__ == "__main__":
    print(warm_tests(), "prepared exact replays")
    native()
    print("1873 blank steps; 12 completed width-two children of width four; 57 terminal ones")
