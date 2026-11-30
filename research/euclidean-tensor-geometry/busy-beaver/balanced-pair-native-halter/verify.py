"""Exact literal replay for two distinct balanced-pair machines."""

from functools import cache

EVAL = "0LB0RC_1RB1RD_1LF0RH_0RG0LE_1LC1RB_0LF1LA_0RD0RD_0RH1LE"
HALT = "0LB0RC_1RB1RD_1LF0RH_0RG0LE_1LC1RB_1RZ1LA_1RH0RD_0RE1LE"


def check(actual, expected):
    if actual != expected:
        raise AssertionError((actual, expected))


def trace(table, head, ones, limit):
    rows = table.split("_")
    state, tape = "D", set(ones)
    for t in range(limit + 1):
        yield t, state, head, tape
        if state == "Z" or t == limit:
            break
        k = 3 * (head in tape)
        mark, move, state = rows[ord(state) - 65][k:k + 3]
        if mark == "1":
            tape.add(head)
        else:
            tape.discard(head)
        head += 1 if move == "R" else -1


def run(table, head, ones, limit):
    for t, state, head, tape in trace(table, head, ones, limit):
        pass
    return t, state, head, tape


@cache
def model(p, m):
    if p == 0:
        return m + 2, 4
    size, cost = 3, m * (p + 1) + p + 5
    for _ in range((m + 1) // 2):
        size, steps = model(p - 2, size)
        cost += steps
    return size, cost


def line(a, b):
    return set(range(a, b + 1))


def trial_count():
    count = 0
    for table, widths in ((EVAL, (0, 2, 4, 6)), (HALT, (0, 2))):
        for p in widths:
            for m in range(1, 18, 2):
                if p == 6 and m > 7:
                    continue
                size, steps = model(p, m)
                for h in (-19, 0, 13):
                    for tail in (set(), {h + 2, h + 5, h + 8}):
                        ones = line(h - p - m, h - p - 1) | {h, h + 1} | tail
                        out = line(h + 2 - p - size, h + 1 - p) | tail
                        check(run(table, h, ones, steps), (steps, "D", h + 2, out))
                        count += 1
    return count


def native():
    entries = (
        (24, 6, 5, ()),
        (102, 8, 9, (10, 11, 12, 13, 15)),
        (156, 10, 13, (12, 13, 15)),
        (230, 12, 17, (15,)),
        (460, 14, 21, (16, 17, 18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 31)),
        (574, 16, 25, (18, 19, 20, 21, 22, 23, 25, 26, 27, 28, 29, 31)),
        (708, 18, 29, (20, 21, 22, 23, 25, 26, 27, 28, 29, 31)),
        (862, 20, 33, (22, 23, 25, 26, 27, 28, 29, 31)),
        (1036, 22, 37, (25, 26, 27, 28, 29, 31)),
    )
    checkpoints = {}
    for t, h, m, tail in entries:
        entry = "D", h, line(h - m - 2, h - 3) | {h, h + 1} | set(tail)
        if t in checkpoints:
            check(checkpoints[t], entry)
        checkpoints[t] = entry
        size, steps = model(2, m)
        value = "D", h + 2, line(h - size, h - 1) | set(tail)
        if t + steps in checkpoints:
            check(checkpoints[t + steps], value)
        checkpoints[t + steps] = value
    terminal = (1236, "Z", 24, line(-19, 21) | {23, 24, 25, 27, 28, 29, 31})
    first_f0 = None
    for t, state, head, tape in trace(HALT, 0, set(), 1236):
        if t in checkpoints:
            check((state, head, tape), checkpoints.pop(t))
        if state == "F" and head not in tape and first_f0 is None:
            first_f0 = t
    check(checkpoints, {})
    check(first_f0, 1235)
    check((t, state, head, tape), terminal)
    check(len(tape), 48)
    return t, len(tape)


if __name__ == "__main__":
    print(trial_count(), "prepared exact replays")
    steps, score = native()
    print(steps, "blank steps;", score, "terminal ones")
