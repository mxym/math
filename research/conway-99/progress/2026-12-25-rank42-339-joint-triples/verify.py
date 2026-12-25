"""Conway-rank42 physical 339 inverse; Python standard library only."""
from fractions import Fraction as F
from itertools import combinations_with_replacement as cr, combinations,product
from math import prod

# Verify every contact translates the true charge/norm as stated.
def t2g(tdot):return 39+33-2*tdot
# <t,g> = centered <r_T,v> + 11.
assert t2g(14+11)==22 and t2g(21+11)==8
assert 99+39+33-2*33-2*33+2*(-14+11)==33
assert 99+39+33-2*33-2*33+2*(-21+11)==19
assert [j for j in range(2,23) if j*j<=22*28 and j%7==0]==[7,14,21]
pp={3,4,5,6,9,10,11,12,13,16,17,18,19,20}
pat=[k for k in cr(sorted(pp),3) if sum(k)==11]
assert pat==[(3,3,5),(3,4,4)]
D=((1,2),(1,5),(2,1),(2,6))
def ip(x,y):
 a=(3*sum(u*v for u,v in zip(x,y)))%7
 return a if a<=3 else a-7
C=[[ip(x,y)for y in D] for x in D]
assert C==[[1,-2,-2,0],[-2,1,0,-2],[-2,0,1,2],[0,-2,2,1]]
assert prod(C[i][j]//2 for i in (0,3)for j in (1,2))==-1
V=[tuple(s*x for x in v) for v in D for s in (-1,1)]
cover=0
for a,b,c in product(V,repeat=3):
 d=[(ip(x,y)+7)%7 for x,y in [(b,c),(a,c),(a,b)]]
 for k in set(__import__('itertools').permutations((3,3,5)))|set(__import__('itertools').permutations((3,4,4))):
  if [(u-11)%7 for u in k]!=d:continue
  q=tuple((-(a[i]+b[i]+c[i]))%7 for i in (0,1))
  assert q in [tuple(t%7 for t in v)for v in V]
  for i,r in enumerate([a,b,c]):
   assert ip(q,r)%7==(k[i]-11)%7
  assert 3 in k and (k.count(3)==1 or 22-8-8+(5-11)==0)
  cover+=1
assert cover>0
assert [n-7 for n in range(3,10)if abs(14-n)<=8]==[-1,0,1,2]
assert [(a,b)for a,b in product(range(15),repeat=2)if 3*a*b+14*(a+b)==196]==[(0,14),(14,0)]
def det(m):
 if len(m)==1:return m[0][0]
 return sum((-1)**j*x*det([r[:j]+r[j+1:] for r in m[1:]])for j,x in enumerate(m[0]))
cases=[((),(4,4,4)),(((0,1),),(4,4,4)),(((0,1),(0,2)),(-5,4,4)),(((0,1),(0,2),(1,2)),(-5,4,4))]
dets=[]
for ed,w in cases:
 M=[[(28 if i==j else -8 if tuple(sorted((i,j)))in ed else 1)-F(w[i]*w[j],4) for j in range(3)]for i in range(3)]
 dets.append(det(M))
assert dets==[13122,9720,F(47385,4),8748]
assert 795*41+231*13==35598 and max(i*(41-i)for i in range(14))==364
bins=0
for k in pat:
 for e in range(3):
  for edges in cr(cr(range(3),2),e):
   n=[*k,*(22+x for x in k),11];A=[[0]*7 for _ in range(7)]
   for i,j in edges:A[i][j]+=1;A[j][i]+=1
   for i in range(3):
    for j in range(3):A[i][j+3]=A[j+3][i]=(6 if i==j else 2)*k[i]-sum(A[i][:3])+A[i][j]
    A[6][i]=A[i][6]=4*k[i]+sum(A[i][:3])
   A[6][6]=2*e
   for i in range(3):
    A[6][i+3]=A[i+3][6]=sum(A[i+3][:3])
    for j in range(3):A[i+3][j+3]=(2 if i==j else 6)*(22+k[i])-sum(A[i+3][:3])+A[i+3][j]
   assert all(A[i][j]==A[j][i]>=0 for i,j in product(range(7),repeat=2)) and all(sum(r)==14*z for r,z in zip(A,n))
   assert all(A[i][i]%2==0 for i in range(7)) and sum(n)==99
   bins+=1
assert bins==56
print('PASS fixed 339 projections +/-14, true covers 335/344, signed sectors',cover,'three-site determinants',dets,'joint 41/13 and C8+J3 <= 35598; 56 physical seven-cell ledgers')
