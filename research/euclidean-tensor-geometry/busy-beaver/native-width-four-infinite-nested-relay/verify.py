#!/usr/bin/env python3
"""Exact relay checks for the six-state arithmetic core and native width-four boot."""
ROWS = ("0RE1LA", "0LH0LB", "0LC1LA", "1LF0LB",
        "1LC1RH", "1RD0LD", "0RG0LE", "1RG1LB")
TABLE = {(state, bit): (int(row[3*bit]), 1 if row[3*bit+1] == "R" else -1,
                         row[3*bit+2])
         for state, row in zip("ABCDEFGH", ROWS) for bit in range(2)}
SWAP = {s: t for s, t in zip("ABCDEFGH", "FBCDEAGH")}
STANDARD = {(SWAP[s], b):(w, d, SWAP[q]) for (s,b),(w,d,q) in TABLE.items()}

def replay(state, head, support, length, table=TABLE):
    support = set(support)
    trace = []
    for _ in range(length):
        read = int(head in support)
        trace.append((state, head, frozenset(support), read))
        write, step, state = table[state, read]
        if write: support.add(head)
        else: support.discard(head)
        head += step
    trace.append((state, head, frozenset(support), int(head in support)))
    return trace

def ck(trace, tick, state, head, support, read):
    actual = trace[tick]
    expected = (state, head, frozenset(support), read)
    if actual != expected:
        raise ValueError((tick, actual, expected))

def native():
    trace = replay("F", 0, (), 63)
    standard = replay("A", 0, (), 63, STANDARD)
    if standard != [(SWAP[s], h, S, b) for s,h,S,b in trace]:
        raise ValueError("A/F renaming or standard blank replay")
    if not all(a[2] in "ABCDEFGH" for a in STANDARD.values()):
        raise ValueError("expected a total nonhalting table")
    for tick, state, h, S in [
        (0,"F",0,()), (1,"D",1,(0,)), (2,"F",0,(0,1)),
        (3,"D",-1,(1,)), (4,"F",-2,(-1,1)), (5,"D",-1,(-2,-1,1)),
        (6,"B",-2,(-2,1)), (7,"B",-3,(1,)), (8,"H",-4,(1,)),
        (13,"G",1,(-4,1)), (24,"G",0,(-4,-3,0)),
        (37,"G",-3,(-6,-3,-1)), (47,"G",-3,(-6,-5,-4,-1)),
        (49,"G",-1,(-6,-5,-4,-1)), (63,"G",-5,(-8,-5,-4,-2))]:
        ck(trace,tick,state,h,S,int(h in S))
    if any(s in "DF" for s,h,S,b in trace[8:]):
        raise ValueError("native arithmetic used a cold helper")
    typed = [(t, int(h+1 in S)) for t,(s,h,S,b) in enumerate(trace) if s=="G" and b]
    if typed != [(13,0),(24,0),(37,0),(44,0),(49,0),(63,1)]:
        raise ValueError(("first distinguishing right neighbor", typed))
    first = {}
    for t,(s,h,S,b) in enumerate(trace):
        first.setdefault((s,b),t)
    if len(first) != 16 or max(first.values()) != 31:
        raise ValueError(("literal slots exercised", first))

def warm():
    for p in range(3,129):
        trace = replay("H",0,(p+1,),6*p+31)
        for t,s,h,S,b in [
            (p+1,"G",p+1,(0,p+1),1), (3*p+4,"G",p,(0,1,p),1),
            (4*p+13,"G",1,(-2,1,p-1),1),
            (4*p+23,"G",1,(-2,-1,0,p-1),0),
            (5*p+21,"G",p-1,(-2,-1,0,p-1),1),
            (6*p+31,"G",-1,(-4,-1,0,p-2),1)]:
            ck(trace,t,s,h,S,b)

def period():
    # The one whole-tape run touches only [-5,1], so an arbitrary right
    # tail from +2 onwards cannot change its state, head or local writes.
    t = replay("G",0,(-3,0,1),24)
    ck(t,11,"G",1,(-3,-2,-1,1),1)
    ck(t,24,"G",-2,(-5,-2,-1,0),1)
    if min(h for s,h,S,b in t[:-1]) != -5 or max(h for s,h,S,b in t[:-1]) != 1:
        raise ValueError("unproved period locality")
    tail_tests = 0
    for start in (-11,0,31):
        for mask in range(256):
            R = {start+2+i for i in range(8) if mask >> i & 1}
            initial = {start-3,start,start+1}|R
            t = replay("G",start,initial,24)
            ck(t,24,"G",start-2,{start-5,start-2,start-1,start}|R,1)
            tail_tests += 1
    return tail_tests

def main():
    native()
    warm()
    tails = period()
    print(f"PASS native width 4 / complete width 2 child; 126 warm witnesses; {tails} tail replays")
if __name__ == "__main__":
    main()
