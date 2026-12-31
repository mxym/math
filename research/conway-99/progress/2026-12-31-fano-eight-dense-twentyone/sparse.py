import itertools as I
from collections import Counter
def canon(g):
 n=len(g);col=[a.bit_count()for a in g]
 while 1:
  sh=[(col[i],tuple(sorted(col[j]for j in range(n)if g[i]>>j&1))) for i in range(n)]
  key={s:i for i,s in enumerate(sorted(set(sh)))};new=[key[s]for s in sh]
  if new==col:break
  col=new
 groups=[[i for i in range(n)if col[i]==c]for c in sorted(set(col))]
 # within a WL-cell all twins need no reorder
 opts=[]
 for G in groups:
  if all((g[i]|(1<<i))==(g[G[0]]|(1<<G[0]))for i in G) or all(g[i]==g[G[0]] for i in G):opts.append([G])
  else:opts.append(I.permutations(G))
 return min(tuple(sum((1<<l)for l,j in enumerate(order)if g[i]>>j&1)for i in order)for q in I.product(*opts)for order in [sum((list(s)for s in q),[])])

import sys
from collections import Counter
from itertools import combinations
k=int(sys.argv[1]);bmin=int(sys.argv[2]);M=k*(k-1)//2-bmin
gs={()}
for t in range(k):
 z=set()
 for g in gs:
  ne=sum(u.bit_count()for u in g)//2
  for m in range(1<<t):
   if ne+m.bit_count()<=M:z.add(canon(tuple(v+((m>>i&1)<<t)for i,v in enumerate(g))+(m,)))
 gs=z
def gram(B):
 n=len(B);a=[list(r)for r in B]
 for i in range(n):a[i][i]=0
 det=1;r=0
 for i in range(n):
  q=next((j for j in range(i,n)if a[j][j]),None)
  if q is None:
   z=next(((r,s)for r in range(i,n)for s in range(i,r)if a[r][s]),None)
   if z is None:break
   q,j=z
   for h in range(i,n):a[q][h]=(a[q][h]+a[j][h])%7
   for h in range(i,n):a[h][q]=(a[h][q]+a[h][j])%7
  if q!=i:
   a[i],a[q]=a[q],a[i]
   for v in a:v[i],v[q]=v[q],v[i]
  p=a[i][i];det=det*p%7;iv=pow(p,-1,7)
  for j in range(i+1,n):
   for h in range(i+1,n):a[j][h]=(a[j][h]-a[j][i]*a[i][h]*iv)%7
  r+=1
 return r<6 or(r==6 and det in (1,2,4))
edges=list(combinations(range(k),2));ct=Counter();total=0;file=open(sys.argv[3],'w')
for G in sorted(gs):
 ed=[(i,j)for i,j in edges if G[i]>>j&1];ne=len(ed)
 for mask in range(1<<ne):
  B=[[2]*k for i in range(k)]
  for q,(i,j)in enumerate(ed):B[i][j]=B[j][i]=4 if mask>>q&1 else 1
  total+=1
  if not gram(B):continue
  b=k*(k-1)//2-ne;h=mask.bit_count();ct[b,h]+=1
  print(k,b,h,''.join(str(B[i][j])for i,j in edges),file=file)
print(total,ct)
