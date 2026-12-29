from itertools import product
# Local convex profiles by cyclic square edge incidence and by loads.
for b in product((0,1),repeat=4):
 k=sum(b);loss=4-k;opp=b[0]*b[2]+b[1]*b[3]
 assert loss>=int(k<4) and loss>=2*int(k<3) and opp>=k-2
for load in range(9):assert load<=2+6*int(load>=3)
# Symbolic linear-combination checks. Coordinate order g,S,d,I,h,s4,s3,O,one.
def r(**kw):
 return tuple(kw.get(c,0) for c in ('g','S','d','I','h','s4','s3','O','one'))
def lin(*xs):
 return tuple(sum(n*v[j] for n,v in xs) for j in range(9))
# Every named vector below is >=0. Doubled d-row avoids half coefficients.
D=r(d=2,g=-1,one=1386);B=r(g=1,S=1,one=-3094);E=r(I=1,S=-4,d=-8,one=5544)
L=r(d=2,h=6,I=-1);Q4=r(s4=1,I=-1,S=3);Q3=r(s3=2,I=-1,S=2);QO=r(O=1,I=-1,S=2)
H=lin((1,L),(1,E),(3,D),(4,B));assert H==r(h=6,g=1,one=-2674)
T=lin((1,Q4),(1,E),(4,D),(1,B));assert T==r(s4=1,g=-3,one=7994)
V=lin((1,Q3),(1,E),(4,D),(2,B));assert V==r(s3=2,g=-2,one=4900)
O=lin((1,QO),(1,E),(4,D),(2,B));assert O==r(O=1,g=-2,one=4900)
assert lin((1,T),(3,H))==r(s4=1,h=18,one=-28)
assert lin((1,V),(2,H))==r(s3=2,h=12,one=-448)
assert lin((1,O),(2,H))==r(O=1,h=12,one=-448)
print('PASS 16 cyclic signatures, 9 loads; exact nonnegative combinations: s4+18h>=28, s3+6h>=224, O+12h>=448')
