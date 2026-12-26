from itertools import combinations,product
from collections import Counter
from math import comb
def inverse(A):
 n=len(A);a=[[*r,*[int(j==i)for j in range(n)]]for i,r in enumerate(A)];det=1
 for j in range(n):
  k=next((i for i in range(j,n)if a[i][j]%7),None)
  if k is None:return 0,None
  if k!=j:a[j],a[k]=a[k],a[j];det=-det
  v=a[j][j]%7;det=det*v%7;a[j]=[x*pow(v,-1,7)%7 for x in a[j]]
  for i in range(n):
   if i!=j:
    q=a[i][j];a[i]=[(x-q*y)%7 for x,y in zip(a[i],a[j])]
 return det%7,[row[n:]for row in a]
def clique(adj,vertices):
 best=0
 def dfs(S,n):
  nonlocal best
  if n>best:best=n
  while S and n+S.bit_count()>best:
   bit=S&-S;S-=bit;dfs(S&adj[bit.bit_length()-1],n+1)
 dfs(vertices,0);return best

def test4(S,cap2=False):
 for ids in combinations(range(len(S)),4):
  a,b,c,d=ids
  tr=[S[i][j]*S[i][k]*S[j][k] for i,j,k in combinations(ids,3)]
  if max(tr)<0:return False
 for i,j in combinations(range(len(S)),2):
  if sum(S[i][j]*S[j][c]*S[c][i]<0 for c in range(len(S))if c not in (i,j))>(2 if cap2 else 3):return False
 return True
for absent in (False,True):
 for n in range(2,7):
  hist=Counter();full=Counter();nkept=0
  for ss in product((1,-1),repeat=comb(n-1,2)):
   A=[[0 if i==j else 1 for j in range(n)]for i in range(n)]
   for (i,j),v in zip(combinations(range(1,n),2),ss):A[i][j]=A[j][i]=v
   d,B=inverse(A)
   if not d or n==6 and d not in (1,2,4)or not test4(A,absent):continue
   V=[]
   for sx in product((1,-1),repeat=n-1):
    x=[1,*sx];w=[sum(a*b for a,b in zip(row,x))%7 for row in B]
    if sum(a*b for a,b in zip(x,w))%7==0:V.append((x,w))
   best=[0]
   def rec(S,old,tail):
    best[0]=max(best[0],len(S))
    for k,i in enumerate(tail):
     x,w=V[i];co=[sum(a*b for a,b in zip(V[j][0],w))%7 for j in old]
     if any(v not in (1,6)for v in co):continue
     last=x+[1 if v==1 else -1 for v in co];M=[r+[v]for r,v in zip(S,last)]+[last+[0]]
     if test4(M,absent):rec(M,old+[i],tail[k+1:])
   rec(A,[],list(range(len(V))));hist[best[0]]+=1
  expected=[{2:1},{3:2},{4:1,5:6},{5:16 if absent else 26},{6:13 if absent else 193}][n-2]
  assert dict(hist)==expected
  print('cap2',absent,n,sorted(hist.items()),flush=True)
