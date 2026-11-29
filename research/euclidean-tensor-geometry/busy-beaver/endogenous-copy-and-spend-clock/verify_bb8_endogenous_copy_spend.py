"""Literal replay for the eight-state endogenous copy-and-spend clock."""
TABLE = {
    "A": ("1LE", "1RB"), "S": ("0RX", "1RX"),
    "E": ("0LX", "1LY"), "X": ("0RS", "1RP"),
    "Y": ("0LE", "0RP"), "P": ("1RB", "1RQ"),
    "B": ("1RA", "0RB"), "Q": ("0RP", "0RB"),
}
RESET = """
X1@0 P0@1 B0@2 A0@3 E1@2 Y1@1 P1@2 Q1@3 B0@4 A0@5
E1@4 Y0@3 E1@2 Y0@1 E1@0 Y1@-1 P1@0 Q0@1 P1@2 Q0@3
P1@4 Q1@5 B0@6 A0@7 E1@6 Y0@5 E1@4 Y0@3 E1@2 Y0@1
E1@0 Y0@-1 E0@-2
""".split()

def clock_marks(n, k, end):
    return {end - n - 1 - 2*j for j in range(k)}

def config(n, k, end):
    marks = set(range(end - n + 1, end + 1))
    return "Y", end - 1, marks | {end + 2, end + 3} | clock_marks(n, k, end)

def run(initial, count, guards=None, origin=0):
    state, head, initial_marks = initial
    marks = set(initial_marks)
    if guards is not None and count != len(guards):
        raise ValueError("Wrong guard list length")
    for i in range(count):
        read = int(head in marks)
        if guards is not None and guards[i] != f"{state}{read}@{head-origin}":
            raise ValueError((i, guards[i], state, read, head-origin))
        write, move, state = TABLE[state][read]
        if write == "1":
            marks.add(head)
        else:
            marks.discard(head)
        head += 1 if move == "R" else -1
    return state, head, marks

def check(actual, expected, where):
    if actual != expected:
        raise ValueError((where, actual, expected))

def main():
    for tick, expected in [(78, config(10, 1, 11)), (258, config(24, 0, 23))]:
        check(run(("A", 0, set()), tick), expected, ("blank start", tick))

    cases = 0
    for n in range(2, 23, 2):
        m = n // 2
        for k in range(6):
            for end in (-15, 0, 13):
                initial = config(n, k, end)
                c, r = end - n + 2, end + n + 3
                payload = set(range(c, r-2, 2))
                raw = ("X", c-3, payload | {r-1, r} | clock_marks(n, k, end))
                copy = 4*m*m + 10*m
                check(run(initial, copy), raw, ("copy", n, k, end))
                if k:
                    target = config(2*n + 4, k-1, end+n+2)
                    total = 4*m*m + 14*m + 10
                else:
                    cap = ("X", r, payload | {r-1, r})
                    check(run(raw, 2*n+4), cap, ("skip", n, end))
                    after = ("X", r-3, payload | {r, r+2, r+4, r+6, r+7})
                    check(run(cap, 33, RESET, r), after, ("reset", n, end))
                    target = config(10, n-1, end+n+9)
                    total = 4*m*m + 14*m + 53
                check(run(initial, total), target, ("full", n, k, end))
                cases += 1
    print(f"PASS blank-start states and {cases} complete tape macro checks")

if __name__ == "__main__":
    main()
