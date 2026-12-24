"""Exact small checks for the neutral parity ledger. Standard library only."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement as cwr, product
from math import floor

radii=[s for s in range(1,53) if 2*s%14==0 and 2*s>=28 and 104-2*s>=14]
assert radii==[14,21,28,35,42]
# A native h and ordinary k of odd charge? NO: both parity-compatible axes are NEUTRAL here.
# Their two neutral halves have residue square 5, hence squared norm 12 mod 14.
assert next(n for n in range(14,100) if n%14==12)==26
for s,t in cwr(radii,2):
    assert (2*s+104-2*t>=104)==(s==t)

nr=[2*s for s in radii]
table={}
for a,b in cwr(nr,2):
    dot=Q(b-a,4)
    for h,k in cwr(nr,2):
        if h+k==Q(a+b,2) and dot.denominator==1 and int(dot)%7==0:
            assert dot*dot<h*k
            table.setdefault((a,b),[]).append((h,k,int(dot)))
wanted={(56,56):[(28,28,0)],(70,70):[(28,42,0)],(84,84):[(28,56,0),(42,42,0)],(28,84):[(28,28,14)],(42,70):[(28,28,7)],(56,84):[(28,42,7)]}
assert table==wanted
assert floor(56*Q(4,9))==24 and floor(56*(Q(4,9)-Q(1,48)))==23
assert [(h,34-h) for h in range(14,18,2)]==[(14,20),(16,18)]
allowed={1,2,4}
dots={abs(Q(6*sum(v),4)) for v in product((-1,1),repeat=4)}
assert dots=={0,3,6} and dots.isdisjoint(allowed)
assert [x for x in (-6,6) if abs(Q(34-12+x,4)) in allowed]==[-6]
def gram(X,G):
    return tuple(tuple(sum(x[i]*G[i][j]*y[j] for i in range(3) for j in range(3)) for y in X) for x in X)
G=tuple(tuple(14 if i==j else 4 for j in range(3)) for i in range(3))
S=((1,1,-1),(1,-1,1),(-1,1,1))
C=gram(S,G)
assert C==tuple(tuple(34 if i==j else -6 for j in range(3)) for i in range(3))
H=((Q(1,2),Q(1,2),0),(Q(1,2),0,Q(1,2)),(0,Q(1,2),Q(1,2)))
assert gram(H,C)==G
for z in product(range(-4,5),repeat=2):
    a,c=z
    if (a-c)%2==0:
        assert max(abs((a+c)//2),abs((a-c)//2))*2==abs(a)+abs(c)
print("PASS",radii,table,"G34<=3; triple and all coordinate inverses checked.")
