#!/usr/bin/env python3
"""Literal replay for the corrected champ_232 outlet and its finite block rewrite."""
PUBLIC = "1RB0RG_1RC1RB_0RD1RZ_0LE0LD_0LF1LE_1RA1LF_1LC0RB"
ORIGINAL = "1RB0RG_1RC1RB_0RD0RH_0LE0LD_0LF1LE_1RA1LF_1LC0RB_1RD1RZ"
PAINTER = "1RB0RG_1RC1RB_0RD1RH_0LE0LD_0LF1LE_1RA1LF_1LC0RB_1RZ0RC"

def require(x, msg):
    if not x:
        raise ValueError(msg)

def transitions(table):
    return {(q, i): (int(row[3*i]), 1 if row[3*i+1]=="R" else -1, row[3*i+2])
            for q,row in zip("ABCDEFGH",table.split("_")) for i in range(2)}

def run(table, state, head, marks, limit):
    T = transitions(table)
    S = set(marks)
    trace = []
    for t in range(limit):
        bit = int(head in S)
        trace.append((state, bit, head))
        b, step, state = T[state, bit]
        if b: S.add(head)
        else: S.discard(head)
        head += step
        if state=="Z":
            break
    return state, head, S, trace

def digit_tape(h, a, ds):
    w = "100" + "11"*a + "00" + "".join("11"*d+"00" for d in ds) + "1"
    return {h+i for i,x in enumerate(w,1) if x=="1"}

def cfin(k,m):
    left = {-1,-4} | {-5-4*j-i for j in range(k) for i in (0,2)}
    right = {4*j+i for j in range(m+1) for i in (0,1)} | {4*(m+1)}
    return left | right

def prepared(N):
    return {-4,-1} | {4*j+i for j in range(N) for i in (0,3)}

def finite_prefix_tests():
    base=transitions(PUBLIC)
    for t in (ORIGINAL,PAINTER):
        core=transitions(t)
        require({k:v for k,v in core.items() if k[0]!="H" and k!=("C",1)}
                =={k:v for k,v in base.items() if k!=("C",1)},"ordinary slots changed")
    native=run(PUBLIC,"A",0,(),3959)
    require(native[:3]==("E",-55,digit_tape(-55,8,[0]+[1]*19)),"public clock or tape")
    for t in (ORIGINAL,PAINTER):
        require(run(t,"A",0,(),3959)==native,"early blank prefix changed")
    for N,clock,score,head in ((2,806,18,-8),(3,6096,60,-44)):
        q,h,S,tr=run(ORIGINAL,"C",0,prepared(N),clock)
        require((q,h,len(S),len(tr))==("Z",head,score,clock),("prepared stop",N))
        require([(i,b) for i,(s,b,x) in enumerate(tr) if s=="H"]==[(1,0),(clock-1,1)],
                ("wrong H use",N))
    for N in (4,5,6,8,20):
        q,h,S,tr=run(ORIGINAL,"C",0,prepared(N),2167)
        tail={4*j+i for j in range(4,N) for i in (0,3)}
        expect={-54,-52,-51,-50,15} | set(range(-47,11)) | tail
        require((q,h,S)==("C",-53,expect),("ignition",N))
        require((min(a[2] for a in tr),max(a[2] for a in tr))==(-54,12),("light cone",N))
        q,h,S,_=run(ORIGINAL,"C",0,prepared(N),2171)
        require((q,h,S)==("E",-55,digit_tape(-55,1,[29,0]+[1]*(N-4))),("digit phase",N))

def outlet_tests():
    for k in (0,1,2,7,20,30):
        for m in range(90):
            initial=cfin(k,m)
            q,h,S,tr=run(ORIGINAL,"C",0,initial,2)
            require((q,h,S,len(tr))==("Z",2,initial-{0},2),("original outlet",k,m))
            q,h,S,tr=run(PAINTER,"C",0,initial,8*(m+1)+2)
            expect={i for i in initial if i<0}|set(range(4*m+6))
            require((q,h,S)==("Z",4*m+6,expect),("output tape",k,m))
            path=[(s,b) for s,b,_ in tr]
            require(path==[("C",1),("H",1),("C",0),("D",0),("E",0),("F",0),("A",0),("B",0)]*(m+1)
                    +[("C",1),("H",0)],("clock or slots",k,m))
            require(len(S)==4*m+2*k+8,("score",k,m))

if __name__=="__main__":
    finite_prefix_tests()
    outlet_tests()
    print("PASS first 3959 blank steps; 2 early prepared stops; correct phase; 540 exact complete outlets")
