#!/usr/bin/env python3
"""Independent of third-party libraries. Run without -O."""
from itertools import product

proof = '1LC0RA_0LE0RD_1LB1RE_1RF0RB_0LF1RA_1LF1LG_1LH1RB_0RE1RZ'
standard = '1LB1RE_0LE0RD_1LA0RC_1RF0RB_0LF1RC_1LF1LG_1LH1RB_0RE1RZ'

def table(s):
    return {(chr(65+i), b): (int(x[3*b]), 1 if x[3*b+1]=='R' else -1, x[3*b+2])
            for i,x in enumerate(s.split('_')) for b in (0,1)}

T = table(proof)
def check(ok):
    if not ok:
        raise AssertionError('tape or claim mismatch')

def run(q,h,S,steps,T=T):
    S=set(S); n=0
    while n<steps and q!='Z':
        w,d,q=T[q,int(h in S)]
        if w: S.add(h)
        else: S.discard(h)
        h+=d; n+=1
    return n,q,h,S

def bank(m,p,h=0):
    return set(range(h-p-m,h-p))
def tail(s,h):
    return {h+i for i,c in enumerate(s) if c=='1'}
def rename(q):
    return {'A':'C','C':'A'}.get(q,q)
U=table(standard)
for (q,b),(w,d,t) in T.items():
    check(U[rename(q),b]==(w,d,rename(t)))

suffs=['','1','01','101011','11001011']
counts=[0]*7
# Ordinary expansion, including strong testing with a nearby but not-yet-touching older bank.
for m,p,t,older in product(range(1,12),range(2,23,2),suffs,[False,True]):
    l=-m-p
    left={l-3,l-4,l-9} if older else set()
    suffix=tail(t,1)
    if p==2:
        n=9; h=1; final=bank(m+1,p,h)|left|suffix
    else:
        n=(2*p-1)*m+4; h=-m-2; final={l-1,-1,0}|left|suffix
    check(run('A',0,bank(m,p)|left|suffix,n)==(n,'A',h,final)); counts[0]+=1

# Allocation collision, with both single and solid older blocks.
for m,p,t,extras in product(range(1,10),range(4,19,2),suffs,[[],[-1,-2,-6]]):
    l=-p-m
    left={l-2}|{l-2+j for j in extras}
    n=(2*p-1)*m+5-p
    final=left|set(range(l-1,l+p-2))|{-1,0}|tail(t,1)
    check(run('A',0,bank(m,p)|left|tail(t,1),n+1)==(n,'Z',l-1,final)); counts[1]+=1

for m,t in product(range(1,22),suffs):
    n=16*m+15
    check(run('A',0,bank(m,4)|tail(t,1),n)==(n,'A',1,bank(m+2,4,1)|tail(t,1))); counts[2]+=1

# Literal split and entire M-independent stopping path.
for m,r in product([2,3,4,7,13,32,87,509],range(2,21)):
    p=2*r; original=bank(m,p)|{0}; passive=bank(m-1,p+1)
    n=2*p+14
    check(run('A',0,original,n)==(n,'A',2,passive|{-3})); counts[3]+=1
    k=2*r-3
    last=2*p+14+16*k*k+15*k
    check(run('A',0,original,last)==(last,'A',2+k,passive|bank(1+2*k,4,2+k)))
    n=64*r*r-130*r+79
    final=passive|set(range(-2*r-1,-2*r+2))|{2*r-2,2*r-1}
    check(len(final)==m+4)
    check(run('A',0,original,n+1)==(n,'Z',-2*r-1,final)); counts[4]+=1

for r in range(2,65):
    d=2*r+2; n=4*r+6
    check(run('C',0,{-d},n)==(n,'A',-2,{-d-1,0})); counts[5]+=1

for r,m in [(2,5),(3,13)]:
    d=2*r+2
    n,q,h,S=run('A',0,{-d},100_000,U)
    check(q=='Z' and len(S)==m+4 and h==-2*r-1)
    counts[6]+=1
    print('full prepared replay:',r,n,len(S))

def g3(m):
    return 2**(m+3)-3
check(g3(g3(1))+4==65537)
for m in range(1,8):
    n=16*m*m+58*m+37
    check(run('A',0,bank(m,6),n)==(n,'A',1,bank(2*m+3,6,1)))
def width8(m):
    t,z=15*m+6,1
    for i in range(m+1):
        t+=16*z*z+58*z+37
        z=2*z+3
    return t,z
t,m=width8(1); u,out=width8(m)
check((t,m,u,out,22+t+u+583)==(859,13,22904002243,65533,22904003707))
print('single mark -10, via proven clock recurrence:',22+t+u+583,out+4)
for n in [3,5,13,32,100]:
    _,q,h,S=run('A',0,set(),n,U)
    check(q=='F' and h==-n and S=={0}|set(range(-n+1,-2)))
print('PASS: positive / contact / width four / split / stop / one mark / complete:', *counts)
