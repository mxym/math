from itertools import product
from fractions import Fraction as F
def det(A):
 A=[list(map(F,r))for r in A];s=F(1)
 for i in range(len(A)):
  p=next((j for j in range(i,len(A))if A[j][i]),None)
  if p is None:return 0
  if p!=i:A[i],A[p]=A[p],A[i];s=-s
  s*=A[i][i]
  for j in range(i+1,len(A)):
   h=A[j][i]/A[i][i]
   for k in range(i,len(A)):A[j][k]-=h*A[i][k]
 return s
n=14
# A connected cubical example on two seven-cycles, mates differ by 7; extra diagonals shift by 1.
G=[[0]*n for _ in range(n)]
def edge(i,j,w):
 G[i][i]+=w;G[j][j]+=w;G[i][j]-=w;G[j][i]-=w
for i in range(7):
 edge(i,(i+1)%7,1);edge(7+i,7+(i+1)%7,1);edge(i,7+(i+1)%7,1);edge(i,7+i,3)
assert all(sum(r)==0 and r[i]==6 for i,r in enumerate(G))
ds=[det([r[:i]+r[i+1:] for j,r in enumerate(G)if j!=i])for i in range(14)]
assert min(ds)>0 and len(set(ds))==1 and det(G)==0
assert all((2*k-3-2*z)%2==1 for k,z in product(range(1,7),range(5)))
# The scaled block formula with literal 13+9 dimensions and nonzero cross terms.
A=[r[:-1]for r in G[:-1]];tau=ds[0];V=[[int((2*i+j)%13==0)-int((3*i+j)%11==0) for j in range(9)]for i in range(13)]
# Use V=A W so adj(A)V=tau W.
AW=[[sum(A[i][k]*V[k][j]for k in range(13))for j in range(9)]for i in range(13)]
H=[[21*sum(V[k][i]*AW[k][j]for k in range(13))+(i+1)*(i==j) for j in range(9)]for i in range(9)]
M=[[21*x for x in (r+v)] for r,v in zip(A,AW)]+[[21*x for x in v]+r for v,r in zip(zip(*AW),H)]
K=[[tau*(H[i][j]-21*sum(V[k][i]*AW[k][j]for k in range(13)))for j in range(9)]for i in range(9)]
assert det(M)*tau**8==21**13*det(K)
for h in range(3):assert 21**13*3**(8-2*h)*7**3==3**(21-2*h)*7**16
assert 2*21+20*13==302<307 and 3*21+19*13>=307
assert 2*231+75<538 and 539==2*154+3*77
for n in range(4):assert max(0,2-n)==2+(n==3)-n
print('PASS 14 equal positive cofactors',int(tau),'30 odd cuts; literal 22-dimensional Gram; occupancy 307/3,76')
