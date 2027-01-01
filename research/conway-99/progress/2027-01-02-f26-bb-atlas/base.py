from itertools import product,combinations,permutations
from collections import Counter
def rk(A):
 A=[list(row)for row in A];n=len(A);k=0;det=1
 for j in range(n):
  i=next((i for i in range(k,n)if A[i][j]%7),None)
  if i is None:continue
  if k!=i:A[k],A[i]=A[i],A[k];det=-det
  x=A[k][j]%7;det=det*x%7;t=pow(x,-1,7)
  for i in range(k+1,n):
   e=A[i][j]*t%7;A[i]=[(a-e*b)%7 for a,b in zip(A[i],A[k])]
  k+=1
 return k,det%7
def root(more=False):
 ed=list(combinations(range(4),2));vp=list(permutations(range(4)));seen=set()
 for w in product((1,-1,2,-2,4,-4),repeat=6):
  if w in seen:continue
  strong=[a for e,z in zip(ed,w)if abs(z)==4 for a in e]
  if len(set(strong))!=len(strong):continue
  E=dict(zip(ed,w))
  seen.update(tuple(E[tuple(sorted((p[a],p[b])))] for a,b in ed)for p in vp)
  G=[[0]*6 for _ in range(6)]
  G[0][1]=G[1][0]=4
  for h in [0,1]:
   for i in range(2,6):G[i][h]=G[h][i]=2
  for e,z in zip(ed,w):i,j=(a+2 for a in e);G[i][j]=G[j][i]=z
  r,d=rk(G)
  if r==6 and d not in (1,2,4):continue
  yield w,r
if __name__=='__main__':
 a=list(root());print(len(a),Counter((r,sum(abs(x)==4 for x in w))for w,r in a))
