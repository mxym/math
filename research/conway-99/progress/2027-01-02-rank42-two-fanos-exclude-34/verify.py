"""Rank 42, 17 by 17 with two Fanos: exact residual-plane checks."""
from fractions import Fraction as F
from itertools import product
from math import isqrt
if not __debug__:
    raise RuntimeError("assertions required")

def sq(x):
    return x>=0 and isqrt(x)**2==x

# Times 5040 the inner product of the projections onto the four end directions.
# A sign +1 or -1 denotes a shore, 0 bright and 2 blind.
def f(x): return x if abs(x)==1 else 0
def u(x): return 9*abs(x)-4
def end(X,Y):
    a,b=map(u,X); c,d=map(u,Y)
    return 360*sum(f(x)*f(y) for x,y in zip(X,Y))+F(8,45)*(5*(a*c+b*d)+2*(a+b)*(c+d))

pins=list(product((1,-1),repeat=2))
for X in pins:
    assert end(X,X)==800
    for Y in pins:
        if X==Y: continue
        if all(x==-y for x,y in zip(X,Y)):assert 80-end(X,Y)==720
        else:assert 80-end(X,Y)==0
    for W in ((2,0),(0,2)):assert end(X,W)==80
assert end((2,0),(2,0))==224 and end((2,0),(0,2))==-64
assert end((1,0),(1,0))==F(1984,5)
assert 2240-360*6+15*18-end((1,0),(1,0))<0
assert 2*(816-6*272+9*99)-4*18-20<30*2
# Rational discriminants of the two antipodal pin blocks, the T pair, and the complement.
for i in range(3):
    v=1440**(4-2*i)*(1440**2-720**2)**i
    assert sq(v*3**(i%2))
    assert sq(45*25*v*(5 if i%2==0 else 15))

def norm(a,b):return 2016-360*(a+b)+15*(a*a+b*b)
loads=[c for c in range(18) if (272-c)**2<=98*(816-c*c)]
assert loads==list(range(11))
rows=[(a,b)for a in loads for b in loads if a<=b and norm(a,b)>=0]
special=[(a,b)for a,b in rows if (a-3)**2+(b-3)**2<=1]
assert special==[(2,3),(3,3)]
for h in (5,15):
    for a,b in special:
        possible=set();same33=set()
        for c,d in rows:
            for e,g in {(c,d),(d,c)}:
                for s,t,l,j in product((-1,1),(-1,1),(-1,1),range(-36,37)):
                    # l=-1 in the same blind set; +1 in the other one.
                    w=144*l+15*(a*e*s+b*g*t)-360*j
                    if sq(h*(norm(a,b)*norm(c,d)-w*w)):
                        possible.add((c,d))
                        if a==b==c==d==3 and l==-1:
                            same33.add((s,t,j,w))
        assert possible==({(0,0),(3,3)} if a==3 else {(2,3)})
        if a==3:assert same33=={(1,1,0,126)}
        print('det class',h,'base',a,b,'possible other blind loads',sorted(possible))
assert norm(2,3)==411 and 30*411>2*5040
assert (30-2*(17//3))*18>58
print('PASS: neither blind-row alternative exists.')
