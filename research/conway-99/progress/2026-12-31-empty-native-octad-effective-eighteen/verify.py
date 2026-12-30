from itertools import combinations,product
from math import comb,ceil
from fractions import Fraction as F
B=list(combinations(range(8),4));assert len(B)==70
for x in map(set,B):
 for y in map(set,B):
  a=[9*(i in x)-2 for i in range(8)];b=[9*(i in y)-2 for i in range(8)]
  pc=F(sum(i*j for i,j in zip(a,b)),18)-F(4*sum(a)*sum(b),18*50)
  assert pc==1+F(9,2)*sum((F(i in x)-F(1,2))*(F(i in y)-F(1,2))for i in range(8))
bad=set()
for b in range(16,35,3):
 for k in range(b//2+1):
  u=b-2*k;l=max(u-u//3,ceil(F(16*u,u+15)))
  if 8+k+l<18:bad.add((b,k))
assert bad=={(16,7),(16,8)}
for x,y in combinations(map(set,B),2):
 p={(int(i in x)+int(i in y))%2 for i in range(8)}
 assert len(p)!=1 or x==set(range(8))-y
pairs=[{2*i,2*i+1}for i in range(4)];P=[set(x)for x in product(*[sorted(z)for z in pairs])]
assert len(P)==16 and all(sum(x<=Y for Y in P)==4 for x in map(set,combinations(range(8),2))if x not in pairs)
X,Y=P[0],P[1];U=set(range(8));C=list(combinations(U-X-Y,2));assert len(C)==3 and X&Y and all(set(z) not in pairs for z in C)
assert 1+29+comb(29,2)+comb(29,3)==4090>2**11
print('PASS 4900 exact scaled projections; 16/7 and 16/8 exceptional ranks both excluded; three common two-sites; binary sphere 4090>2048')
