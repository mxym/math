from fractions import Fraction as F
from itertools import product
from math import prod
# Basis I,D,B^tB,J; implement multiplication using only the SRG and design.
I,D,T,J=[tuple(int(i==j)for j in range(4))for i in range(4)]
def add(*a):return tuple(map(sum,zip(*a)))
def sc(k,v):return tuple(k*x for x in v)
table={(0,j):x for j,x in enumerate((I,D,T,J))}
table.update({(1,1):(12,-1,-1,2),(1,2):(0,0,-1,8),(1,3):sc(10,J),(2,2):(0,0,12,32),(2,3):sc(56,J),(3,3):sc(77,J)})
def mul(x,y):return add(*(sc(a*b,table[tuple(sorted((i,j)))])for i,a in enumerate(x)for j,b in enumerate(y)))
L=(9,-3,-1,1);S=add(sc(3,L),sc(F(2,11),J))
assert mul(L,L)==sc(21,L) and mul(L,J)==sc(0,J)
assert (9-4+1)*77==21*22
assert S==add((27,-9,0,1),sc(-3,add(T,sc(F(-16,22),J))))
assert mul(S,J)==sc(14,J) and mul(S,S)==add(sc(63,S),sc(F(-98,11),J))
assert [s for s in range(7)if (77+14*(2*s-11)-63*s)%49==0]==[2]
p=7
def rank(A):
 A=[list(r)for r in A];pos=0
 for j in range(len(A[0])):
  i=next((i for i in range(pos,len(A)) if A[i][j]%p),None)
  if i is None:continue
  A[i],A[pos]=A[pos],A[i];a=A[pos];iv=pow(a[j]%p,-1,p)
  for k in range(pos+1,len(A)):
   c=A[k][j]*iv%p
   A[k]=[(x-c*y)%p for x,y in zip(A[k],a)]
  pos+=1
 return pos
# Parameterize diagonal S with 2D nonzero block and one radical.
count=[0,0]
for a,b in product(range(1,7),repeat=2):
 for u in product(range(7),repeat=3):
  if not any(u):continue
  s=(pow(a,-1,7)*u[0]**2+pow(b,-1,7)*u[1]**2)%7
  if u[2]==0 and s!=2:continue
  A=[[(a,b,0)[i]*(i==j)-4*u[i]*u[j] for j in range(3)]for i in range(3)]
  assert rank(A)==(3 if u[2] else 1)
  count[bool(u[2])]+=1
sq={i*i%7 for i in (1,2,3)}
assert 27**21*22%7 not in sq and 2 in sq and -2*pow(11,-1,7)%7 not in sq
# Check every mod4 even-diagonal 4x4 and all 2x2 pivots, including split on nonsquare off diagonal.
from itertools import permutations,combinations
def det4(A):
 return sum((-1)**sum(i>j for x,i in enumerate(q)for j in q[x+1:])*prod(A[i][j]for i,j in enumerate(q))for q in permutations(range(4)))%4
n=0
for bits in product((0,2),repeat=4):
 for off in product(range(4),repeat=6):
  A=[[0]*4 for _ in range(4)]
  for i in range(4):A[i][i]=bits[i]
  for (i,j),x in zip(combinations(range(4),2),off):A[i][j]=A[j][i]=x
  d=det4(A)
  if d%2:n+=1;assert d==1
for r,s in product((16,18),range(0,22)):
 if 3**s*7**r%4!=3:continue
 assert s%2==1 and (22-s-1)%2==0 and 22-r in (4,6)
print('PASS real 22 / F7 native 16,nonnative 18; rank-one models',count,'odd determinant matrices',n,'22-principal divisors 3*7^6 / 3*7^4')
