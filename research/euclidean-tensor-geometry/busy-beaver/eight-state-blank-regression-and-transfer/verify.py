"""Reproduce two explicit eight-state machines. Run: python3 verify.py"""
R = "0RG1RB_1RH1LC_1LB0LD_1LC1RE_0RF1RC_1LC1RE_1LF1RA_1RZ1RA"
T = "0RG0RB_1RA1RE_1LF0LD_1LC1RE_0RD0RH_0RG0LD_1RE1RA_1LC1RZ"


def require(test, message):
    if not test:
        raise AssertionError(message)


def parse(table):
    rows = table.split("_")
    require(len(rows) == 8 and all(len(v) == 6 for v in rows), "table shape")
    out = {}
    for name, row in zip("ABCDEFGH", rows):
        for value in (0, 1):
            w, d, q = row[3*value:3*value+3]
            require(w in "01" and d in "LR" and q in "ABCDEFGHZ", "instruction")
            out[name, value] = int(w), 1 if d == "R" else -1, q
    return out


def run(program, marks, steps, q="A", h=0):
    tape = set(marks)
    for i in range(steps):
        if q == "Z":
            raise AssertionError(f"early halt: {i} instead of {steps}")
        w, delta, q = program[q, int(h in tape)]
        if w:
            tape.add(h)
        else:
            tape.discard(h)
        h += delta
    return q, h, tape


def blank_zipper(table, limit):
    # Separate implementation: a list on either side of the head, independent
    # table decoding and movement. Only used for R's complete finite trace.
    rows = [tuple(row[i:i+3] for i in (0, 3)) for row in table.split("_")]
    left, right, v, h, q = [], [], 0, 0, 0
    for tick in range(1, limit+1):
        cmd = rows[q][v]
        written = int(cmd[0])
        if cmd[1] == "L":
            right.append(written)
            v = left.pop() if left else 0
            h -= 1
        else:
            left.append(written)
            v = right.pop() if right else 0
            h += 1
        if cmd[2] == "Z":
            marks = {h-i for i, bit in enumerate(reversed(left), 1) if bit}
            marks.update(h+i for i, bit in enumerate(reversed(right), 1) if bit)
            if v:
                marks.add(h)
            return tick, h, marks
        q = ord(cmd[2]) - ord("A")
    raise AssertionError("no halt by limit")


def canonical(a, r, h, ones):
    return (set(range(h-2*r-a, h-2*r)) |
            set(range(h-1, h-2*r, -2)) |
            {h+i for i in ones})


def regression():
    p = parse(R)
    for tick, h, r, w in ((26, 0, 0, 4), (151, 7, 5, 2),
                          (462, 16, 11, 2), (1137, 29, 19, 2),
                          (2528, 50, 31, 1)):
        require(run(p, (), tick) == ("A", h, canonical(5, r, h, range(w))),
                f"R at tick {tick}")
    final = set(range(-17, -12)) | set(range(-11, 50, 2)) | {50, 51, 52}
    require(len(final) == 39, "R score")
    require(run(p, (), 2531) == ("Z", 53, final), "R sparse tape")
    require(blank_zipper(R, 2531) == (2531, 53, final), "R zipper tape")
    print("R: 2531 transitions, 39 ones; both simulators agree on every final cell")


def controller():
    p = parse(T)
    good = stops = 0
    for a in range(1, 19):
        for r in range(9):
            for initial in ((), (0, 1)):
                for tail in ((), (0, 3), (1, 2, 5)):
                    start = canonical(a, r, 0, (*initial, *(a+3+i for i in tail)))
                    h = a+1
                    end = canonical(1, r+a+1, h, (0, 1, *(2+i for i in tail)))
                    clock = 2*a*a+(4*r+9)*a+5
                    require(run(p, start, clock) == ("A", h, end), "T transfer")
                    good += 1
                    for ell in range(4, a+3):
                        start = canonical(a, r, 0, (*initial, ell,
                                                    *(ell+1+i for i in tail)))
                        j = ell-4
                        d = r+2+j
                        y = -2*r-2-j
                        bank = a-1-j
                        end = (set(range(y-bank+1, y+1)) |
                               set(range(y+2, y+2*d+1, 2)) |
                               {ell} | {ell+1+i for i in tail})
                        clock = 8+2*r+j*(4*(r+2)+5)+2*j*(j-1)+2*d+3
                        require(len(end) == a+r+2+len(tail), "T score")
                        require(run(p, start, clock) == ("Z", ell+1, end), "T halt")
                        stops += 1
    for n in range(15):
        r, h = 1+2*n, 2+2*n
        require(run(p, (), 12+4*n*n+16*n) ==
                ("A", h, canonical(1, r, h, (0, 1))), "T blank checkpoint")
    require((good, stops) == (972, 8262), "T test counts")
    print(f"T: {good} full transfers, {stops} full-tape conditional halts, "
          "15 blank-run checkpoints")


if __name__ == "__main__":
    regression()
    controller()
