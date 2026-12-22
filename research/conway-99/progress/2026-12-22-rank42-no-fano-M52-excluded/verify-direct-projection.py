"""Two degree-two signed companion projections, recomputed directly."""
from collections import Counter
from itertools import product
from math import isqrt

OMIT={(0,14),(0,16),(0,18),(0,20),(0,24),(1,21),(1,27),(2,26),(2,28),(3,35),(3,37)}
def admissible(a,t):
    return (a>=0 and t>=11*a and (t-a)%2==0 and not (a==0 and 0<t<14)
            and not (a==1 and t<=19) and (a,t)!=(2,24) and (a,t) not in OMIT)

sign={}
for n in range(1,7):
    x,y=min((x,y) for x,y in product(range(7),repeat=2) if (x*x+y*y)%7==n)
    for j in range(8):
        sign[x,y]=(-1)**j
        x,y=(2*x-2*y)%7,(2*x+2*y)%7
assert len(sign)==48
def tally(shift,n):
    scale=3 if shift else 1
    bounds=[isqrt(2*n*scale**2*g) for g in (2,4,2,4)]
    row=Counter()
    for u,v,w,x in product(*(range(-b,b+1) for b in bounds)):
        if shift and (w%3 or x%3 or (u+v)%3):
            continue
        h=4*u*u-2*u*v+2*v*v+4*w*w-2*w*x+2*x*x
        if h>14*n*scale**2:
            continue
        for a in (((2*u+4)%9-4,) if shift else (0,3)):
            y,rem=divmod(126*n-(9//scale**2)*h+11*a*a,9)
            if rem or not admissible(a,y) or not (9*y-11*a*a)%7:
                continue
            inv=pow(scale,-1,7)
            weight=sign[(u+5*v)*inv%7, -(w+5*x)*inv%7]
            row[a,y]+=(1+(a!=0))*weight
    return {k:m for k,m in row.items() if m}
for s,want in [(False,{(0,26):4}),(True,{(0,26):4,(2,32):4,(4,44):8})]:
    assert not tally(s,1)
    assert tally(s,2)==want
    print(s,'norm-four projection',want)
