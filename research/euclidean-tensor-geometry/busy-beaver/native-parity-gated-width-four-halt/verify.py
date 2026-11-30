#!/usr/bin/env python3
"""Exact literal replays for the native parity-gated width-four halter."""

TABLE = "1LB1LA_1LH1LC_1LF1LC_0RG0LE_1LC1RH_0LA1LA_1RE0RD_1RD1RZ".split("_")


def advance(q, h, tape, n):
    tape = set(tape)
    for _ in range(n):
        assert q != "Z", "halt occurred earlier than the proposed clock"
        j = 3 * (h in tape)
        w, d, q = TABLE[ord(q) - ord("A")][j : j + 3]
        if w == "1":
            tape.add(h)
        else:
            tape.discard(h)
        h += 1 if d == "R" else -1
    return q, h, tape


def dense(h, p, m):
    return set(range(h - p - m, h - p))


def batch_clock(m):
    k = (m + 1) // 2 if m % 2 else m // 2 + 1
    return m + 20 + 10 * k * k + 22 * k


def replay_batch(h, m, tail, far=()):
    x = h - 4 - m
    far = set(far)
    tail = set(tail)
    current = advance("D", h, dense(h, 4, m) | {h} | tail | far, m + 18)
    assert current == (
        "D", x, dense(x, 2, 3) | set(range(x, h-3)) | {h-2, h-1} | tail | far
    )
    c = x
    low = 3
    steps = m + 18
    for _ in range((m + 1) // 2 if m % 2 else m // 2):
        q, hh, s = current
        assert (q, hh) == ("D", c)
        assert (s & set(range(c-low-2, c+2))) == dense(c, 2, low) | {c,c+1}
        dt = 4*low+20
        new = advance(q, hh, s, dt)
        assert new == ("D", c+2, dense(c+2, 2, low+5) | far | {i for i in s if i>c+1})
        c += 2
        low += 5
        steps += dt
        current = new
    if m % 2:
        assert c == h-3
        assert advance(*current, 2) == ("D", h-1, dense(h-1, 4, low) | {h-1} | tail | far)
        assert steps + 2 == batch_clock(m) and 2*low == 5*m+11
        return ("D", h-1, low)
    assert c == h-4
    assert current == ("D", c, dense(c, 2, low) | {c,h-2,h-1} | tail | far)
    dt = 4*low+22
    end = dense(h+1, 5, low+5) | {h-3,h-2,h-1} | tail | far
    assert advance(*current, dt) == ("Z", h, end)
    assert steps + dt == batch_clock(m)
    return ("Z", h, low+5)


def expected(m):
    h = 0
    ticks = 0
    rounds = 0
    while True:
        ticks += batch_clock(m)
        rounds += 1
        if m % 2 == 0:
            return rounds, ticks, h, 8 + 5*(m//2)
        h -= 1
        m = (5*m+11)//2


def main():
    # Raw all-zero launch, split into two exact preparatory width-two calls.
    initial = advance("C", 0, set(), 36)
    assert initial == ("D", -4, set(range(-9,-6)) | {-4,-3,-2,-1,1,2,3})
    middle = advance(*initial, 32)
    assert middle == ("D", -2, set(range(-12,-4)) | {-2,-1,1,2,3})
    before = advance(*middle, 52)
    assert before == ("D", 0, set(range(-15,-2)) | {1,2,3})
    start = advance(*before, 2)
    assert start == ("D", 2, set(range(-15,-2)) | {2,3})
    assert replay_batch(2,13,{3}) == ("D",1,38)
    assert replay_batch(1,38,{3}) == ("Z",1,103)
    assert advance(*start, 677) == ("D", 1, set(range(-41,-3)) | {1,3})
    final = ("Z", 1, set(range(-106,-3)) | {-2,-1,0,3})
    assert advance("C",0,set(),5297) == final
    assert len(final[2]) == 107

    count = 0
    for h in (-11,0,18):
        for m in range(1,45):
            x = h-4-m
            k = (m+1)//2 if m%2 else m//2+1
            low = x-5-3*k
            for tail in ({h+3,h+50},{h+1,h+2,h+96}):
                replay_batch(h,m,tail,{low-1,low-5,low-8})
                count += 1
    for m in (1,2,3,4,5,6,8,9,10,11,12,13,15,16,19,21):
        rounds,ticks,h,b = expected(m)
        z = 3*m+11
        assert rounds == (z & -z).bit_length()
        tail = {1,7}
        q,hh,s=advance("D",0,dense(0,4,m)|{0}|tail,ticks)
        assert (q,hh,s)==("Z",h,dense(h+1,5,b)|{h-3,h-2,h-1}|tail)
    print(f"PASS {count} translated batches; 16 complete prepared orbits; native 5297 steps / 107 ones")


if __name__ == "__main__":
    main()
