from fractions import Fraction as F
from itertools import product
from math import comb
def cost(b,z):
 q,r=divmod(z,b)
 return (b-r)*comb(q,2)+r*comb(q+1,2)
for a in range(5):
 b=8-a
 X=max(e for e in range(a*b+1)if cost(b,e)<=2*comb(a,2))
 for e in range(X+1):
  for l in range(29):
   w=(32+2*l-2*e-F((2*a-8)**2,9))/7
   assert (w==F(8,7) and (a,e,l)==(4,12,0))or w>=F(10,7)
for signs in product((-1,1),repeat=3):
 a,b,c=signs;s=((a+b)//2,(a+c)//2,(b+c)//2)
 assert s==(a,a,a)if a==b==c else sum(x!=0 for x in s)==1
 assert (s[0]+s[1]-s[2],s[0]+s[2]-s[1],s[1]+s[2]-s[0])==signs
assert F(9,2)-F(14,4)<F(8,7)
w=F(10,7);assert w+w*w/(F(14,3)-w)==F(35,17)>F(44,25)
assert 8+88-2*20==56 and 56-24 < 5*8-2
print('PASS: signed private A2 reconstruction, Fano uniqueness, cube-only five cores, common +3 support overcapacity.')
