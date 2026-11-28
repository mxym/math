#!/usr/bin/env python3
"""Fixed certified arithmetic instances of the box-fibre argument."""
from fractions import Fraction as F
from itertools import product
from math import ceil, floor, gcd

def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out

def add(a,b):
    return [x+y for x,y in zip(a,b)]

def val(w,t):
    r=0
    for x in reversed(w):
        r=r*t+x
    return r

def feasible(box,w):
    return all(lo<=x<=hi for (lo,hi),x in zip(box,w))

def fibre(q, box, particular, centre, gain):
    d=len(q)-1
    D=len(box)-1
    assert d>=1 and len(centre)==D-d+1
    w=max(hi-lo for lo,hi in box)
    radius=F(w,gain)
    real=add(particular,mul(q,centre))
    assert feasible(box, real)
    table={(0,)*d:(1,())}  # a_{t-1},...,a_{t-d}; count and one path
    cap=0
    for t,(lo,hi) in enumerate(box):
        if t < len(centre):
            digits=range(ceil(centre[t]-radius),floor(centre[t]+radius)+1)
        else:
            digits=(0,)
        cap=max(cap,len(digits))
        next_table={}
        for state,(count,witness) in table.items():
            fixed=particular[t]+sum(x*y for x,y in zip(q[1:],state))
            for digit in digits:
                if lo<=fixed+q[0]*digit<=hi:
                    new=(digit,)+state[:-1]
                    earlier = next_table.get(new,(0,()))[0]
                    next_table[new]=(earlier+count,witness+(digit,))
        table=next_table
    c,path=table.get((0,)*d,(0,()))
    return c,add(particular,mul(q,path[:D-d+1])) if c else None,cap

q=[-3,2]
alpha=F(3,2)
checked=0
for t in (-2,0,2):
    box=[(-3,3)]*3
    truth={w for w in product(range(-3,4),repeat=3) if val(w,alpha)==t}
    a_star=[10**40+1,-10**60]
    z=[t,0,0]
    particular=add(z,mul(q,a_star))
    centre=[-a_star[0]+F(1,4),-a_star[1]-F(1,6)]
    count, witness, cap=fibre(q,box,particular,centre,1)
    assert count==len(truth)
    assert not count or tuple(witness) in truth
    assert cap<=13
    checked+=count

# Genuine three-point, non-coefficientwise Möbius symmetry; large binary radix.
b=2**80+7
x1,x2=F(3*b-13,b-4),F(4*b-13,b-3)
assert gcd(3*b-13,b-4)==gcd(4*b-13,b-3)==1
assert x1==3+F(1,4-b) and x2==4-F(1,b-3)
assert 3+F(1,4-x1)==x2 and 3+F(1,4-x2)==b
q=mul(mul([-b,1],[-(3*b-13),b-4]),[-(4*b-13),b-3])
assert all(val(q,x)==0 for x in (b,x1,x2))
mu=abs(q[0])
assert mu>=sum(map(abs,q[1:]))
gain=(b-1)*(2*b-9)*(3*b-10)
w=mul([13,-7,1],[13,-7,1])
y=val(w,b)
assert (b-4)**4 * val(w,x1)==(b-3)**4 * val(w,x2)==y
half=(mu-1)//2
box=[(-half,half)]*5
a_star=[-10**200,10**130]
particular=add(w,mul(q,a_star))
assert [val(particular,x) for x in (b,x1,x2)]==[val(w,x) for x in (b,x1,x2)]
centre=[-a_star[0]+F(1,4),-a_star[1]]
count,witness,cap=fibre(q,box,particular,centre,gain)
assert count==1 and witness==w and cap<=6

# Twisted reciprocal boundary at even degree; X -> -1/X.
for b in (3,5,7,11,29):
    D=8
    q=[-b,1-b*b,b]
    lo=q+[0]*(D+1-len(q))
    R=[x+(-1)**i*lo[D-i] for i,x in enumerate(lo)]
    cap=(b*b-1)//2
    assert max(map(abs,R))==2*cap
    assert val(R,b)==val(R,F(-1,b))==0
    first=[0]*(D+1)
    second=first[:]
    for i in range(D//2):
        j=D-i
        first[i]=max(-cap,R[i]-cap)
        second[i]=first[i]-R[i]
        first[j]=(-1)**i*first[i]
        second[j]=(-1)**i*second[i]
    assert [a-c for a,c in zip(first,second)]==R
    assert first!=second and val(first,b)==val(second,b)
    assert all(abs(x)<=cap for x in first+second)
print(f"PASS fibres: {checked} brute-force solutions; one 81-bit three-point "
      "orbit solution; five exact twisted-box collisions")
