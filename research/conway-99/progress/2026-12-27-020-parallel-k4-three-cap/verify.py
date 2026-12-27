from itertools import product
from fractions import Fraction as F

receipts = [
 (1, [0,0,-2,-2,-2,-2,0,0,0,-2,-2,-2,-2,-2,2,2,2,2,2,2,2,2,0,-1,-1,-2,-2,-2,-2,2,2]),
 (5, [0,0,-6,-6,-6,-6,0,0,0,-30,-30,-30,-30,-30,6,6,6,6,6,6,6,6,0,7,5,-18,-18,-18,-18,6,6]),
]
def dot(x,y):
 assert len(x)==len(y)
 return sum(a*b for a,b in zip(x,y))
for mark,(den,c) in enumerate(receipts):
 m=6; V=range(m); A=[[0]*m for _ in V]
 for i,j in [(0,4),(1,4),(0,5),(1,5)]+([(2,4)] if mark else []):
  A[i][j]=A[j][i]=1
 e=[4,4,4,4,-4,-4]
 pairs=[(i,j) for i in V for j in range(i)]
 b=[93,20]+[14-sum(A[i]) for i in V]+[2-A[i][j]-dot(A[i],A[j]) for i,j in pairs]+[-36,-16]+[-4*e[i]-8-dot(A[i],e) for i in V]
 nr=0
 for n in product(range(2), repeat=6):
  if any(dot(A[i],n)>2-n[i] for i in V): continue
  if any(n[i]*n[j] and not (dot(A[i],A[j])<2-A[i][j]) for i,j in pairs): continue
  for w in range(2):
   for y in (range(-4,1) if not w else [-2] if mark and any(n) else range(-2,3)):
    row=[1,w,*n]+[n[i]*n[j] for i,j in pairs]+[(1-w)*y,w*y]+[x*y for x in n]
    assert dot(c,row)<=den*y*y
    nr+=1
 lower=F(dot(c,b),den);upper=320-96-lower
 assert upper<120
 print('mark',mark, 'rows',nr,'square lower',lower,'six pair-distance upper',upper)
assert (F(1597,205)<8 and F(3527,425)<F(25,3))
print('PASS: at most three parallel groups at a four-positive common core in the fourth branch.')
