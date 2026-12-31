"""If a pure signed-two Fano system has no unpinned positive triangle, every balanced clique is physically concurrent."""
from itertools import combinations as cb
from collections import deque,Counter
def seven(n):
 # normalize G_0i=+1. Bits index (non-anchor) pairs.
 es=list(cb(range(1,n),2));N=1<<len(es)
 def mat(k):
  G=[[int(i!=j)for j in range(n)]for i in range(n)]
  for s,(i,j)in enumerate(es):G[i][j]=G[j][i]=1-2*(k>>s&1)
  return G
 def orbit(k):
  assert k<N;Q=deque([k]);O={k}
  while Q:
   a=Q.popleft();g=mat(a)
   for r in range(n-1):
    p=list(range(n));p[r],p[r+1]=p[r+1],p[r];u=p[0]
    y=sum((g[u][p[i]]*g[u][p[j]]*g[p[i]][p[j]]<0)<<z for z,(i,j)in enumerate(es))
    if y not in O:O.add(y);Q.append(y)
  return O
 E=set(range(N))
 while E:
  k=min(E);O=orbit(k);assert O<=E;E-=O;yield k,len(O),mat(k)
def rankdet(A):
 a=[[x%7 for x in R]for R in A];h=1;r=0;n=len(a);m=len(a[0])
 for j in range(m):
  i=next((i for i in range(r,n)if a[i][j]),None)
  if i==None:continue
  if i!=r:a[i],a[r]=a[r],a[i];h=-h
  b=a[r][j];h=h*b%7;inv=pow(b,-1,7)
  for s in range(r+1,n):
   c=a[s][j]*inv%7
   if c:
    for t in range(j,m):a[s][t]=(a[s][t]-c*a[r][t])%7
  r+=1
 return r,h%7
def poss(g):
 n=len(g);A=[[2*x%7 for x in R]for R in g];r=rankdet(A)[0]
 if r>6:return False
 if r==6:
  det=set()
  for I in cb(range(n),6):
   rr,h=rankdet([[A[i][j]for j in I]for i in I])
   if rr==6:det.add(h)
  assert det and (det<={1,2,4} or det<={3,5,6});return det<={1,2,4}
 return True
