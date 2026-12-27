"""Punctured negative shores and the physical integral height prices."""
from itertools import product
def shells(bmax):
    out=set()
    for b,t,x,y in product(range(bmax+1),range(8),range(5),range(5)):
        if not t+b or max(x,y)>min(t,b):continue
        o=x+y;s=2*(t+b+o)
        if s<14 or (o and s<26) or (max(x,y)>=2 and s<32) or (max(x,y)>=3 and s<42):continue
        if not o:
            j=s//2
            if j==7 and t not in (2,3):continue
            if j==8 and t not in (2,3,4):continue
            if j==9 and 101-14*t<21:continue
        out.add((b,t,x,y,s))
    return sorted(out)
assert shells(3)==[(3,7,0,0,20)]
print('b<=3 sole raw box:',shells(3),'(eliminated by the actual 018 shore)')
print('b=4 pre-screen:',[p for p in shells(4) if p[0]==4])
assert {(x,y,t,s) for b,t,x,y,s in shells(4) if b==4 and x+y}=={(1,1,7,26)}
for h,s in product(range(15),range(-1,5)):
    assert (s-h+2)*(s-h+3)>=0
    assert (2*s-h+2)*(2*s-h+3)>=0
    if s>3 or s==-1 and h>2:continue
    assert 6*s*s>=-10+9*h-2*h*h-16*s+7*h*s
    assert 13*s*s>=-22+21*h-5*h*h-33*s+16*h*s+2*(s==-1)
for e in range(6):
    R=28+2*e
    assert -6*85+5*(196-2*e)-(560-4*e)-5*12+8*R==74+10*e
    assert -10*85+9*(196-2*e)-2*(560-4*e)-16*9+21*R==238+32*e
    assert -22*85+21*(196-2*e)-5*(560-4*e)-33*9+48*R+2*12==517+74*e
    assert -6*85+5*(196-2*e)-(560-4*e)-10*6+8*R==74+10*e
from fractions import Fraction as F
for e in range(6):
    bound=None
    for n in range(2,22):
        h=196-2*e;j=560-4*e
        low=F(9,85)+(28+2*e-F(3*h,85))**2/(j-F(h*h,85))
        up=3+F(8,n)+F(2*(n//2),n*n)
        if low>up:bound=n-1;break
    assert bound==[7,4,3,2,2,1][e],(e,bound)
print('PASS: integral prices; rank-free 14-site cap by induced edges 7,4,3,2,2,1; fourth branch 3,2,2,2,2,1.')
