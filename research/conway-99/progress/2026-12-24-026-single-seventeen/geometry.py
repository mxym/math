from fractions import Fraction as F
from itertools import product,permutations
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mm(A,B):return [[dot(a,b)for b in zip(*B)]for a in A]
def inv(A):
 n=len(A);a=[r[:]+[F(i==j)for j in range(n)]for i,r in enumerate(A)]
 for i in range(n):
  j=next(j for j in range(i,n)if a[j][i]);a[i],a[j]=a[j],a[i];v=a[i][i];a[i]=[t/v for t in a[i]]
  for j in range(n):
   if j!=i and a[j][i]:k=a[j][i];a[j]=[v-k*w for v,w in zip(a[j],a[i])]
 return [r[n:]for r in a]
def tr(A):return list(map(list,zip(*A)))
def plus(a,b,c=1):return [u+c*v for u,v in zip(a,b)]
def ktab(za,zb):
 edges=set()
 def e(i,j):edges.add(tuple(sorted([i,j])))
 for z,t in enumerate([7,7,8,8,9,10]):e(0,1+z);e(1+z,t);e(1+z,11+z)
 for j in range(11,19):e(0,j)
 M=[(7,8),(17,18),(11+za,9),(11+zb,10)]
 for i,j in M:e(i,j)
 q=[2,*[0]*6,*[-1]*12]
 P=[[F(27*(i==j)-9*(tuple(sorted((i,j))) in edges)+1,63)for j in range(19)]+[F(q[i])]for i in range(19)]+[list(map(F,q))+[F(26)]]
 E=[[F(i==j)for j in range(20)]for i in range(20)]
 frozen=[E[19],E[0],*E[1:7],*[plus(E[i],E[j])for i,j in M]]
 rest=[11+j for j in range(6)if j not in(za,zb)]
 U=[*[plus(E[i],E[j],-1) for i,j in M],*(E[j] for j in rest)]
 C=mm(frozen,P);L=mm(C,tr(frozen));R=mm(U,P);A=mm(R,tr(frozen));B=mm(mm(A,inv(L)),tr(A))
 K=[plus(a,b,-1)for a,b in zip(mm(R,tr(U)),B)]
 S=[list(map(F,s[:4]))+[F(v,2)for v in s[4:]] for s in product((1,-1),repeat=8)if s[2]+s[3]+sum(s[4:])==0]
 return K,S
data=[(2,3),(2,6),(2,7),(3,3),(2,3),(3,6),(2,7),(3,3),(2,7),(3,6),(2,3),(3,3),(2,6),(3,7),(3,3),(3,3),(2,3),(2,3),(2,3),(2,3),(2,3)]
out=[]
for (a,b),(j,k) in zip([(a,b)for a,b in permutations(range(6),2) if a!=4 and b!=5],data,strict=True):
 K,S=ktab(a,b)
 S4=[0,1,2,3] if k==3 else [0,1,2,6]if k==6 else [0,1,3,7]
 R=inv([[K[i][s]for s in S4]for i in S4]);P=min(dot(v,[dot(r,v)for r in R])for v in [[w[s]for s in S4]for w in S]);U=1/K[j][j]
 assert U>F(123,100) and P>F(94,25),(a,b,U,P)
 out.append((U,P))
print('PASS exact 21 true single-double root diagrams,',min(u for u,p in out),min(p for u,p in out))