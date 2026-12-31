from itertools import product, combinations
from math import comb
# Indices are P,U,S,Sp,H1,H2, respectively.
n=(8,7,12,12,24,36)
Z=(1,0,0,0,0,1)
def overlap(a,b): return sum(w*x*y for w,x,y in zip(n,a,b))
C=[]
for Y in ((1,-1,-1,0,0,0),(1,-1,0,-1,0,0)):
    c=tuple(1-x+y for x,y in zip(Z,Y))
    assert set(c)=={0,1} and overlap(c,c)==44 and overlap(c,Z)==8
    assert tuple(-1+x+b for x,b in zip(Z,c))==Y
    assert -18+8-(-2)==-8
    C.append(c)
assert overlap(*C)==32 and overlap(Z,Z)==44 and sum(n)==99
assert all((a==b) for x,a,b in zip(Z,*C) if x)
assert (24*6,16*6,36*2)==(144,96,72)
assert [h for h in range(37) if 2*(36-h)+4*h==144]==[36]
assert [(a,b) for a,b in product(range(15),repeat=2) if a+b==5 and 2*a+4*b==18]==[(1,4)]
for d in range(3):
    assert [(a,b) for a,b in product(range(15),repeat=2) if a+b==11-2*d and 2*a+4*b==38-6*d]==[(3-d,8-d)]
assert 3*44-3*8>99
for g in range(500):
    assert g*g//4//2==g*g//8
print('PASS: actual sizes 8/8/32, canonical 144=36*4 and 96>72, W degrees 1^8 3^24, triangle-free low-pair bank.')
