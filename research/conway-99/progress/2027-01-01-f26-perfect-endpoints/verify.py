from itertools import product
from math import comb
def rank(rows):
 piv={}
 for x in rows:
  while x:
   i=x.bit_length()
   if i not in piv:piv[i]=x;break
   x^=piv[i]
 return len(piv)
# new eight-site block plus the all-one column in a space of odd size
m=[(3<<(2*(i//2)))|256 for i in range(8)]+[511]
assert rank(m)==5
assert [t for t in (2,4,6,8)if 2*(t*(t-1)-t//2)>=13*t]==[8]
assert 2*(8*7-4)==13*8
assert 45-2*9+5==32 and 45-2*8+5==34
Q=((1,13,0),(2,6,6),(0,8,6));size=(8,52,39)
assert all(sum(x)==14 for x in Q)
assert all(size[i]*Q[i][j]==size[j]*Q[j][i]for i,j in product(range(3),repeat=2))
assert all(sum(Q[i][k]*Q[k][j]for k in range(3))==12*(i==j)+2*size[j]-Q[i][j]for i,j in product(range(3),repeat=2))
print('PASS: only the full eight can give a projection dependence; ranks 32/34; exact 8+52+39 quotient')
