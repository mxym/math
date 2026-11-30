"""Exact literal replay, including the entire finite standard blank run."""
TABLE = {
    "A": ("1RS", "1RB"), "S": ("0RP", "1RZ"),
    "E": ("1LX", "1LY"), "X": ("0RQ", "1LQ"),
    "Y": ("0LE", "0RP"), "P": ("1LY", "1RS"),
    "B": ("1RA", "1RB"), "Q": ("0LA", "1RX"),
}

def config(n, k, b, L):
    ones = set(range(L - n + 1, L + 1))
    ones.update(L - n - 1 - 2*j for j in range(k))
    ones.update(L + 2 + 2*j for j in range(b + 1))
    return "Y", L - 1, ones

def replay(initial, moves):
    state, head, original = initial
    ones = set(original)
    for t in range(moves):
        write, direction, state = TABLE[state][head in ones]
        if write == "1":
            ones.add(head)
        else:
            ones.discard(head)
        head += 1 if direction == "R" else -1
        if state == "Z":
            return t + 1, (state, head, ones)
    return moves, (state, head, ones)

def require(got, want, case):
    if got != want:
        raise ValueError((case, got, want))

def main():
    cases = 0
    for n in range(2, 29, 2):
        m = n // 2
        for b in range(6):
            for k in range(6):
                for L in (-19, 0, 13):
                    c, R = L - n + 2, L + n + 2*b + 2
                    raw = 4*m*m + (8+4*b)*m
                    if k == 1:
                        moves = raw + 6
                        ones = {c-5, c-3, c-2} | set(range(c, R+1, 2))
                        finish = ("Z", c-1, ones)
                    elif k == 0:
                        moves = 4*m*m + (12+4*b)*m + 2*b + 11
                        finish = config(2, n+b+1, 0, R+1)
                    else:
                        moves = 4*m*m + (12+4*b)*m + 2*b + 14
                        finish = config(2*n+2*b+8, k-2, 0, R+2)
                    require(replay(config(n,k,b,L), moves), (moves,finish), (n,k,b,L))
                    cases += 1

    checkpoints = [
        (20,2,2,3), (50,12,0,9), (277,2,13,24),
        (307,12,11,30), (537,32,9,46), (1767,72,7,82),
        (7397,152,5,158), (31427,312,3,314), (130657,632,1,630),
    ]
    time, state = 0, ("A", 0, set())
    for tick, n, k, L in checkpoints:
        moves, state = replay(state, tick-time)
        require((moves,state), (tick-time,config(n,k,0,L)), ("blank",tick))
        time = tick
    finish = ("Z", -1, {-5,-3,-2} | set(range(0,1265,2)))
    require(replay(state, 401958), (401958,finish), "last mark on the blank run")
    require((time+401958,len(finish[2])), (532615,636), "literal blank time and score")
    print(f"PASS {cases} complete macro cases; blank halt: 532615 steps, 636 ones")

if __name__ == "__main__":
    main()
