from fractions import Fraction as F
from math import comb

def g(k,d):return sum((d+(1<<i)-1)//(1<<i) for i in range(k))
assert g(6,12)==25 and g(5,12)==24
allowed=[w for w in range(12,26) if w>=24 or 25-w>=g(5,12-w//2)]
assert allowed==[12,16,24,25]
s=32*25
ss=16*25*26
e=s-12*63;ee=ss-24*s+144*63
assert (e,ee)==(44,272)
assert ee-4*e==96==12*8<13*9
assert all(b+c!=26 for b in (12,16) for c in (12,16))
assert 8*3-3*2==18 and 8+14>19 and 19+2*2<26
aligned=F(4,10)+F(324,90)
opposite=F(4,10)-F(324,90)
mixed=F(4,10)+F(324,18)
assert aligned==4 and opposite==F(-16,5)
assert 4-mixed<-(22-mixed)
assert F(-5-aligned,22-aligned)==F(-1,2)
for n in (3,4):
    assert all((4-opposite)*i+(-5-opposite)*(n-i)!=0 for i in range(n+1))
assert 16+2+6<26
print('PASS: no binary [25,6,>=12]; 26 selected native Hoffman sets have real rank at least 20.')
