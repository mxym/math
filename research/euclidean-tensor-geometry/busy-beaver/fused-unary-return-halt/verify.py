#!/usr/bin/env python3
"""Literal replay for the fused unary return and reachable G1 halt."""
ROWS = "1RC1RH_1RA1RD_0LD0RC_1LE0RG_0LF1RB_1LF1LA_0RH1RZ_0RF0RG"
TABLE = {(chr(65+i),j): row[3*j:3*j+3]
         for i,row in enumerate(ROWS.split("_")) for j in (0,1)}

def run(q,h,tape,n):
    tape = set(tape)
    for i in range(n):
        assert q != "Z", (i,q,h)
        w,d,q = TABLE[q,int(h in tape)]
        if w == "1":
            tape.add(h)
        else:
            tape.discard(h)
        h += 1 if d == "R" else -1
    return q,h,tape

def check():
    cases = 0
    for p in range(1,71):
        x = 1-2*p
        dt = p*p+9*p+13
        for tail in ((), (4,), (4,5), (5,7,8,11)):
            inp = {-p-1} | set(tail)
            mid = run("D",0,inp,p*p+7*p+6)
            assert mid == ("H",2,{x-2,x-1,x} | set(tail)), (p,tail,mid)
            out = run("D",0,inp,dt)
            assert out == ("Z",x+2,{x-2,x-1}|set(range(x+1,4))|set(tail)), (p,tail,out)
            cases += 1
    assert run("B",0,(),6) == ("F",4,{0})
    assert run("B",0,(),18) == ("D",4,{-1})
    assert run("B",0,(),68) == ("H",6,{-5,-4,-3})
    assert run("B",0,(),82)[0] == "G"
    assert run("B",0,(),83) == ("Z",-1,{-5,-4}|set(range(-2,8)))
    print(f"PASS: {cases} prepared families and standard 83-step G1 halt")

if __name__ == "__main__":
    check()
