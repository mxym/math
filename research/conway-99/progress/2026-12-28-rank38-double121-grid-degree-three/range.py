"""Exact tests that a new column belongs to the range of an old positive Gram."""
from itertools import combinations
def make_test(a,second=False):
 f,g,v,diag=(-2,11,44,42) if second else(1,-9,27,28)
 n=len(a);K=[[v*(i==j)+f+g*(row>>j&1)for j in range(n)]for i,row in enumerate(a)]
 W=[row[:]for row in K];ix=[];old=1
 for j in range(n):
  h=len(ix);p=next((p for p in range(h,n)if W[p][j]),-1)
  if p<0:continue
  W[h],W[p]=W[p],W[h];x=W[h][j]
  for i in range(h+1,n):
   y=W[i][j];W[i][j]=0
   for s in range(j+1,n):
    W[i][s],rem=divmod(x*W[i][s]-y*W[h][s],old);assert not rem
  old=x;ix.append(j)
 r=len(ix);G=[[K[i][j] for j in ix]+[int(i==j) for j in ix]for i in ix];den=1
 for i in range(r):
  p=G[i][i];assert p>0
  for j in range(r):
   if j==i:continue
   q=G[j][i]
   for k in range(2*r):
    if k==i:continue
    G[j][k],rem=divmod(p*G[j][k]-q*G[i][k],den);assert not rem
   G[j][i]=0
  den=p
 adj=[row[r:]for row in G];assert all(G[i][j]==den*int(i==j)for i in range(r)for j in range(r))
 # Verify even the claimed inverse independently by multiplying exact integers.
 assert all(sum(K[ix[i]][z]*adj[k][j]for k,z in enumerate(ix))==den*int(i==j)for i in range(r)for j in range(r))
 rs=[sum(row)for row in adj];free=[(i,[K[i][j]for j in ix])for i in range(n)if i not in ix]
 def good(m):
  subset=[j for j,i in enumerate(ix)if m>>i&1];z=[f*s+g*sum(row[j]for j in subset)for s,row in zip(rs,adj)]
  if diag*den<f*sum(z)+g*sum(z[j]for j in subset):return False
  return all(den*(f+g*(m>>j&1))==sum(s*t for s,t in zip(row,z))for j,row in free)
 return good
def tail(a,rows,inertia):
 n=len(a);assert n==51 and len(rows)==len(set(rows)) and all(x<1<<n for x in rows)
 assert all((a[i]>>j&1)==(a[j]>>i&1)and(i!=j or not(a[i]>>j&1))for i in range(n)for j in range(n))
 ranks=[inertia([[v*(i==j)+f+g*(row>>j&1)for j in range(n)]for i,row in enumerate(a)])for v,f,g in [(27,1,-9),(44,-2,11)]]
 if min(ranks)<0 or ranks[0]>44 or ranks[1]>54:return ('whole',0)
 K=make_test(a);B=make_test(a,True);ms=[x for x in rows if K(x)and B(x)];have=[[0]*n for _ in range(n)]
 for x in ms:
  pts=[i for i in range(n)if x>>i&1]
  for i in pts:have[i][i]+=1
  for i,j in combinations(pts,2):have[i][j]+=1
 for i in range(n):
  for j in range(i,n):
   need=14-a[i].bit_count() if i==j else 2-(a[i]>>j&1)-(a[i]&a[j]).bit_count()
   if have[i][j]<need:return ('missing',len(ms))
 raise ValueError(('open physical panel',a,len(ms)))
