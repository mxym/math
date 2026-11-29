"""Whole-tape, literal transition tests for the two machines in README.md."""
F = "0RG1RB_1RA1RE_1LF0LD_1LC1RE_0RD0RH_0RG0LD_1RE1RA_1LC1RZ"
W = "0RD1RB_1RA1RE_1LF0LD_1LC1RE_0RD0RH_0RG0LD_0RH1RA_1LC0RG"


def need(ok, message):
    if not ok:
        raise AssertionError(message)


class Tape:
    def __init__(self, code, cells=(), head=0, state="A"):
        self.rows = [tuple(row[i:i+3] for i in (0, 3)) for row in code.split("_")]
        need(len(self.rows) == 8, "eight states")
        self.cells, self.h, self.q, self.clock = set(cells), head, state, 0

    def step(self):
        need(self.q != "Z", "unexpected earlier halt")
        bit = int(self.h in self.cells)
        instruction = self.rows[ord(self.q)-ord("A")][bit]
        if instruction[0] == "1":
            self.cells.add(self.h)
        else:
            self.cells.discard(self.h)
        self.h += 1 if instruction[1] == "R" else -1
        self.q = instruction[2]
        self.clock += 1

    def run(self, ticks):
        for _ in range(ticks):
            self.step()

    def word(self, text):
        for token in text.split():
            need(self.q == token[0] and int(self.h in self.cells) == int(token[1]),
                 f"literal path: {token} at step {self.clock}")
            self.step()

    def check(self, q, h, cells):
        need((self.q, self.h, self.cells) == (q, h, cells),
             f"complete tape at step {self.clock}, state {q}, head {h}")


def bank(a, h=0, gap=None):
    out = set(range(h-a, h)) | {h, h+1}
    if gap is not None:
        out.update((h-a-gap-1, h-a-gap-2))
    return out


def left(p, k):
    return {-2*i for i in range(1, k+1)} | set(range(-2*k-p-1, -2*k-1))


def offset(s, delta):
    return {i+delta for i in s}


def wall(p, k, s, x=0):
    return offset(left(p, k) | set(range(2, 2*s+1, 2)) | {2*s+1}, x)


def double_time(a):
    return 2*a*a+13*a+23


def preliminary(a):
    return 2*a*a+11*a+15


def comparison():
    rounds = final = 0
    for a in range(1, 26):
        for gap in (None, 3, 4, 5, 7, 9, 12):
            b, h = 2*a+5, a+3
            t = Tape(F, bank(a, gap=gap))
            t.run(double_time(a))
            t.check("A", h, bank(b, h, None if gap is None else gap-2))
            rounds += 1
    for a in range(1, 8):
        for n in range(5):
            t = Tape(F, bank(a, gap=2*n+2))
            b, h = a, 0
            for j in range(n):
                t.run(double_time(b))
                h += b+3
                b = 2*b+5
                t.check("A", h, bank(b, h, 2*(n-j)))
            x, s = h-b-1, b+2
            t.run(preliminary(b))
            t.check("D", x, wall(2, 0, s, x))
            t.word("D0 C0 F1 D1 E0 D1 E1 H0 C0 F1 D0 C1 D0 C0 F0 G1 "
                   "A1 B0 A1 B0 A1 B1 E1 H0 C0 F1 D1 E0 D1 E1 H1")
            support = set(range(-5, 1)) | set(range(2, 2*s+1, 2)) | {2*s+1}
            t.check("Z", x+5, offset(support, x))  # x+4 is the write position
            need(len(t.cells) == (a+5)*2**n+4, "exact score")
            final += 1
    t = Tape(F)
    t.run(12)
    t.check("A", 2, bank(3, 2))
    return rounds, final


def phase_words():
    cases = 0
    for p in range(2, 19, 2):
        for k in range(16):
            for s in range(3, 19):
                t = Tape(W, wall(p, k, s), state="D")
                t.word("D0 C0 F1 " + "D0 C1 "*k)
                y = -2*k-3
                mid = set(range(y-p+2, y+1)) | set(range(y+2, 0, 2))
                mid |= {0} | set(range(2, 2*s+1, 2)) | {2*s+1}
                t.check("D", y, mid)
                t.word("D1 " + "E0 D1 "*(k+1) + "E1 H0 C0 F1 " + "D0 C1 "*(k+1))
                if p > 2:
                    u, pp, kk, length = 2, p-2, k+2, 18+8*k
                    t.word("D1 " + "E0 D1 "*(k+2) + "E1")
                else:
                    u, pp, kk, length = 4, 2*k+6, 1, 30+8*k
                    t.word("D0 C0 F0 G1 " + "A1 B0 "*(k+2) +
                           "A1 B1 E1 H0 C0 F1 D1 E0 D1 E1")
                residual = offset(left(pp, kk), u)
                t.check("H", u, residual | set(range(u, 2*s+1, 2)) | {2*s+1})
                need(t.clock == length, "wall prefix time")
                t.word("H1 G0 "*(s-u//2) + "H1 G1")
                h = 2*s+2
                t.check("A", h, residual | {h-1})
                t.word("A0 D0 C0 F1 D0 C0 F0 G1 A1 B0")
                t.check("A", h, residual | bank(3, h))
                need(h-4-max(residual) == 2*s-u, "budget")
                cases += 1
    return cases


def complete_seed():
    t = Tape(W, {-5, -4, -1, 0, 1})
    # One unbroken run; no resetting the tape or fast-forwarding its contents.
    for tick, x, p, k, s in ((28, -2, 2, 0, 3),
                             (138, 2, 6, 1, 5),
                             (10130, 4, 4, 3, 61)):
        t.run(tick-t.clock)
        t.check("D", x, wall(p, k, s, x))
    need(all("Z" not in row for row in W.split("_")), "W contains a halt")
    return t.clock


if __name__ == "__main__":
    regular, finite = comparison()
    phases = phase_words()
    tick = complete_seed()
    print(f"F: {regular} regular rounds; {finite} full finite trajectories")
    print(f"W: {phases} whole-tape phase-prefix/erase/reset cases; "
          f"five-mark seed checked without interruption to step {tick}")
