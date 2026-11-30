#!/usr/bin/env python3
"""Exact literal replay for the five-/six-state callable Ackermann evaluator."""
from itertools import product

ROWS = (
    "1RF1RB",  # A
    "0LD0RB",  # B
    "0LD1RZ",  # C: C0 is the sixth working-state alias, C1 is not used
    "0LE1RA",  # D
    "1LE1LA",  # E
    "1LC0RF",  # F: entry and return
)
FIVE = dict(zip("ABDEF", ("1RF1RB","0LD0RB","0LE1RA","1LE1LA","1LB0RF")))
SIX = dict(zip("ABCDEF", ROWS))

def require(a, message):
    if not a:
        raise ValueError(message)

def assemble(rows):
    return {(state, bit): (int(row[3*bit]), 2*(row[3*bit+1]=="R")-1, row[3*bit+2])
            for state,row in rows.items() for bit in (0,1)}

def make_mask(cells):
    # Two unbounded bitmasks, one for each half-line.
    out = [0,0]
    for x in cells:
        sign = int(x<0)
        out[sign] |= 1<<(~x if sign else x)
    return tuple(out)

def walk(machine, state, head, mask, n):
    tape = list(mask)
    right = head
    active = set()
    for tick in range(n):
        if state=="Z":
            return tick,state,head,tuple(tape),right,active
        right = max(right,head)
        s = int(head<0)
        j = 1<<(~head if s else head)
        bit = bool(tape[s]&j)
        active.add((state, int(bit)))
        w,d,state=machine[state,bit]
        tape[s] = tape[s]|j if w else tape[s]&~j
        head += d
    return n,state,head,tuple(tape),right,active

def bank(h,m,p):
    return set(range(h-p-m,h-p))

def tail(h, w):
    return {h+i+1 for i,v in enumerate(w) if v=="1"}

def ack(r,m):
    # Independent numerical oracle for the small replay range.
    if r<=1:
        return m+r+1
    if r==2:
        return 2*m+3
    if r==3:
        return 2**(m+3)-3
    n=1
    for _ in range(m+1):
        n=ack(r-1,n)
    return n

def clock(p,m):
    if p==1:
        return 5
    if p==2:
        return 10*m+7
    if p==3:
        return 10*m*m+34*m+19
    n=1
    T=(2*p+1)*m+2
    for i in range(m+1):
        T+=clock(p-1,n)
        if i<m:
            n=ack(p-2,n)
    return T

def storage():
    return assemble(FIVE),assemble(SIX)

def raw_tests():
    five,six=storage()
    n=0
    for p,m,h,w in product([*range(1,37),64,128,171],range(1,11),(-13,9),("", "101", "01101","111001011101")):
        t=tail(h,w)
        old=make_mask(bank(h,m,p)|t)
        if p==1:
            ticking=5
            qx=h+1
            expected=bank(h+1,m+1,1)|t
        else:
            ticking=(2*p+1)*m+1
            qx=h-m-1
            expected={h-p-m-1,h}|t
        a=walk(five,"F",h,old,ticking)
        b=walk(six,"F",h,old,ticking)
        require(a[:5]==b[:5]==(ticking,"F",qx,make_mask(expected),h),("raw macro",p,m,h,w,a,b))
        require(("C",1) not in b[5] and ("C",0) in b[5],"wrong sixth slot")
        if p>=2 and m>=2:
            require({s for s,_ in b[5]}==set("ABCDEF"),"not all six states active")
        n+=1
    return n

def complete_tests():
    five,six=storage()
    n=0
    for p,m,h,w in product(range(1,5),range(1,4),(-7,4),("", "101110011")):
        timer=clock(p,m)
        t=tail(h,w)
        z=make_mask(bank(h+1,ack(p-1,m),p)|t)
        x=walk(five,"F",h,make_mask(bank(h,m,p)|t),timer)
        y=walk(six,"F",h,make_mask(bank(h,m,p)|t),timer)
        require(x[:5]==y[:5]==(timer,"F",h+1,z,h),("complete call",p,m,h,w))
        require(("C",1) not in y[5],"unexpected halt")
        n+=1
    return n

def repeated_tests():
    _,six=storage()
    n=0
    for p,m,k in ((1,1,3),(1,2,3),(2,1,2),(2,3,2),(3,1,2),(3,2,2)):
        marks=bank(0,m,p)|set(range(1,2*k,2))
        old=make_mask(marks)
        t=0
        for j in range(k):
            t+=clock(p+j,m)
            m=ack(p+j-1,m)
            h=2*j+1
            y=walk(six,"F",0,old,t)
            remaining=set(range(h,2*k,2))
            require(y[:5]==(t,"F",h,make_mask(bank(h,m,p+j)|remaining),h-1),
                    ("nested top-level word",p,k,j))
            require(("C",1) not in y[5],"unexpected halt")
            n+=1
            t+=1
    return n

if __name__=="__main__":
    require(ROWS[-1]=="1LC0RF","the entry relay must move left")
    a,b,c=raw_tests(),complete_tests(),repeated_tests()
    require(ack(4,1)==65533 and clock(5,1)==14314854511,"symbolic Ackermann check")
    print("PASS",a,"literal raw calls,",b,"complete calls,",c,"repeated-word returns")
