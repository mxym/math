from itertools import permutations,product
from collections import Counter
from fractions import Fraction
from math import prod
sgn=lambda p:(-1)**sum(x>y for i,x in enumerate(p)for y in p[i+1:])
G=tuple(tuple(16 if i==j else 2 if (i-j)%5 in(1,4)else 4 for j in range(4))for i in range(4))
B=((1,0,4,1),(0,0,3,4),(4,3,0,0),(1,4,0,1))
def dot(c,d):return sum(c[i]*B[i][j]*d[j]for i in range(4)for j in range(4))%7
def norm(c):return (5-dot(c,c))%7
SC=((7,7,7,7,0),(7,7,7,5,2),(7,7,7,4,3),(7,7,5,5,4))
states=[sorted(set(permutations(c)))for c in SC]
def tt(c,d,r):
 # c,d are five products measured against same oriented pencil
 return (2+dot(c,d)+4*(norm(c)*r+norm(d)*pow(r,-1,7)))%7
ang=(-8,-6,-5,-4,-3,-2,-1,0)

assert sum(sgn(p)*prod(G[i][p[i]]for i in range(4))for p in permutations(range(4)))==53136
assert all(sum(G[i][r]*B[r][j]for r in range(4))%7==int(i==j)for i,j in product(range(4),repeat=2))
hist=[Counter(norm(c)for c in a)for a in states]
assert hist==[{5:5},{1:10,5:10},{3:10,5:10},{1:10,2:5,3:5,4:10}]
# Every ordered c,d can occur only with a nonzero residual. Compare the closed formula with the literal vectors.
for a,b in product(states,repeat=2):
 for c,d0 in product(a,b):
  for sign in (-1,1):
   d=tuple(sign*x for x in d0)
   for u in range(1,7):
    for w in range(1,7):
     literal=(2+dot(c,d)+4*(u*norm(d)*pow(w,-1,7)+w*norm(c)*pow(u,-1,7)))%7
     assert literal==tt(c,d,w*pow(u,-1,7)%7)
   if sign==-1:
    same=all((x-y)%7==0 for x,y in zip(c,d))
    if same:
     assert all((tt(c,d,r)==0)==(r==1)for r in range(1,7))
     assert a==b and a!=states[3]
c=states[0][0]
assert [tt(c,c,pow(3,k,7))for k in range(6)]==[0,1,3,4,3,1]
assert [tuple(i for i in ang if i%7==tt(c,c,pow(3,k,7)))for k in range(4)]==[(0,),(-6,),(-4,),(-3,)]
print("PASS: 75 ordered spectra, four nonzero-tail rows, common six-label formulas, opposite-diagonal actual angles 0/-6/-4/-3 at C6 distances 0/1/2/3.")
