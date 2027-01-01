from itertools import combinations,product
from fractions import Fraction as F
from collections import Counter
BITS=['0000010000000010110010101101','0000010010001110100110110101']
def inv(A,p=0):
 n=len(A);norm=(lambda x:x%p) if p else F
 a=[[norm(x) for x in r]+[norm(i==j)for j in range(n)]for i,r in enumerate(A)]
 for i in range(n):
  j=next((j for j in range(i,n)if a[j][i]),None)
  if j is None:return None
  a[i],a[j]=a[j],a[i];v=pow(a[i][i],-1,p) if p else 1/a[i][i];a[i]=[norm(x*v)for x in a[i]]
  for j in range(n):
   if j!=i:
    v=a[j][i];a[j]=[norm(x-v*y)for x,y in zip(a[j],a[i])]
 return [r[n:]for r in a]
def inertia(A):
 a=[list(map(F,r))for r in A];pos=neg=zero=0
 while a:
  n=len(a);p=next((i for i in range(n)if a[i][i]),None)
  if p is None:
   edge=next(((i,j)for i in range(n)for j in range(i)if a[i][j]),None)
   if edge is None:zero+=n;break
   i,j=edge
   for k in range(n):a[i][k]+=a[j][k]
   for k in range(n):a[k][i]+=a[k][j]
   continue
  v=a[p][p];pos+=v>0;neg+=v<0
  le=[i for i in range(n)if i!=p];a=[[a[i][j]-a[i][p]*a[p][j]/v for j in le]for i in le]
 return pos,neg,zero
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mv(A,x):return tuple(dot(r,x)for r in A)
def run(bits):
 g=[[14*int(i==j)for j in range(8)]for i in range(8)];it=iter(bits)
 for i in range(8):
  for j in range(i):g[i][j]=g[j][i]=2-4*int(next(it))
 assert inertia(g)==(8,0,0)
 for S in combinations(range(8),6):
  G=inv([[g[i][j]for j in S]for i in S],7)
  if G is not None:break
 else:raise ValueError('no nondegenerate anchors')
 T=[];Y=[]
 for x in product((0,1,-1),repeat=6):
  y=tuple(z%7 for z in mv(G,x))
  if dot(x,y)%7!=2:continue
  s=tuple(dot([r[i]for i in S],y)%7 for r in g)
  if not set(s)<={0,1,6}:continue
  s=tuple(-1 if a==6 else a for a in s)
  if s<tuple(-a for a in s):continue
  T.append(s);Y.append(y)
 G0=inv(g);lift=[0,1,2,-4,4,-2,-1]
 K=[[lift[dot(y,[t[i]for i in S])%7]-dot(s,mv(G0,t))for t in T]for s,y in zip(T,Y)]
 assert K==list(map(list,zip(*K)))
 z=inertia(K);print('basis',S,'projective types',len(T),'inertia (+,-,0)',z,'ordinary cap',36+z[1])
 return len(T),z
assert [run(b) for b in BITS]==[(26,(16,10,0)),(12,(4,4,4))]
for k in [4,5]:
 assert all(2*k*p+k*q+2*r-q*r<=2*k for p in [0,1]for q in range(3)for r in range(k+1)if not p or not(q or r))
print('PASS: exact finite signatures and rational inertias.')
