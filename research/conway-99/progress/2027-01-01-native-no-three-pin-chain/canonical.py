from collections import defaultdict
def sig(G,C,H,P,M):
 n=len(G);m=(1<<n)-1
 def mk(L):return sum(1<<x for x in L)
 colors=[]
 for i in range(n):
  t=(C>>i&1,)
  for a,b in ((P[0],M[0]),(P[1],M[1]),H):
   t+=(0 if a>>i&1 else 1 if b>>i&1 else 2,)
  colors.append(t)
 v=defaultdict(list)
 for i,t in enumerate(colors):v[t].append(i)
 def wl(R):
  while True:
   Z=[];M=[mk(r)for r in R]
   for r in R:
    if len(r)==1:Z.append(r);continue
    x=defaultdict(list)
    for i in r:x[tuple((G[i]&m).bit_count()for m in M)].append(i)
    Z.extend(x[k]for k in sorted(x))
   if len(Z)==len(R):break
   R=Z
  return R
 def bfs(R):
  R=wl(R)
  if len(R)==n:
   L=[r[0]for r in R];return tuple(colors[j]for j in L),tuple(mk(q for q,j in enumerate(L)if G[i]>>j&1)for i in L)
  j=min((len(r),i)for i,r in enumerate(R)if len(r)>1)[1]
  return min(bfs(R[:j]+[[i],[t for t in R[j]if t!=i]]+R[j+1:])for i in R[j])
 return bfs([v[t]for t in sorted(v)])
