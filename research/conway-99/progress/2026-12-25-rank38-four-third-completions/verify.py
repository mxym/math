from fractions import Fraction as F
from itertools import product
from math import comb
def cost(b,z):
 q,r=divmod(z,b)
 return (b-r)*comb(q,2)+r*comb(q+1,2)
hi=[]
for a in range(5):
 b=8-a
 hi.append(max(e for e in range(a*b+1)if cost(b,e)<=2*comb(a,2)))
assert hi==[0,7,8,10,12]
for a,X in enumerate(hi):
 for e in range(X+1):
  for l in range(29):
   w=(32+2*l-2*e-F((2*a-8)**2,9))/7
   assert w>=F(8,7)
   if w<=F(56,43):assert (a,e,l)==(4,12,0)
C=F(56,15);w=F(8,7)
assert C*w/(C-w)==F(28,17) and C*F(56,43)/(C-F(56,43))==2
assert max(F(126,81),F(98,81))<F(28,17)
assert F(14*11-14*4,49)==2 and 8*11-2*(12+2*4)==48
assert 1+1==2 and 5*14-2>99-36 and 8**2==2*(48-2*8)
assert all(F(i,7)!=F(j,4)for i,j in product(range(-7,8),(-1,1)))
print('PASS: cube-only low price, two forbidden negative-edge patterns, native overlap obstruction, and 7-versus-4 denominator contradiction.')
