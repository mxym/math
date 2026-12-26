"""Exact arithmetic for the physical degree theorem, Zhang, Yongxian."""
from math import comb

# Native Hoffman intersections and signed intersection budgets.
assert [j for j in range(23) if (44-2*j)%14==0 and 44-2*j>=28]==[1,8]
valid=[]
for r in range(7):
    for s in range(12):
        if r+s==3 and (s==0 or r>=2):
            valid.append((r,s))
assert valid==[(2,1),(3,0)]
assert 8-2*11+23==9 and 23+23-24==22

def base(b,m,t):
    return (10+b)*m-t-(37-b), comb(m,2)

def cap(b,m,t):
    lo,hi=base(b,m,t)
    if b==0 and t:
        hi=hi-comb(t,2)+t-1
    return lo,hi

# Verifies bounds for any selected five opponents, and the degree-four
# type constraint, not only when the full neighborhood has size five.
for b in (0,1):
    for t in range(6):
        need,avail=cap(b,5,t)
        assert need>avail,(b,t,need,avail)
assert [cap(0,5,t) for t in [3,4,5]]==[(10,9),(9,7),(8,4)]
assert [t for t in range(5) if cap(1,4,t)[0]<=cap(1,4,t)[1]]==[2,3,4]
for d in range(5):
    for t in range(d+1):
        if d<4 or t>=2:
            assert 2*d-t<=6
print("PASS: Hoffman intersections 1/8; M,J = (2,1)/(3,0); no five-neighbor subfamily; degree-four edged center needs >=2 edged neighbors; global T <= 2S.")
