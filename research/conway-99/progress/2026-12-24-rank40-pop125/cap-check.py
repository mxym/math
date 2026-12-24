"""Rank-40 true 018 decompositions at 022 and 024; no raw 016 or 026."""
from itertools import product,combinations,permutations
from collections import Counter
from functools import lru_cache
from math import prod
def dot(x,y):return sum(a*b*c for a,b,c in zip(x,y,(1,1,1,3)))%7
def neg(x):return tuple(-i%7 for i in x)
V=list(product(range(7),repeat=4))
def solve(s):
 q=next(x for x in V if dot(x,x)==s%7)
 norm,lam,cap,cost,mp=(12,-2,4,14,{0:0,2:2,5:-2}) if s==24 else (50,-6,7,56,{1:-6,6:6,3:10,4:-10})
 xx=[x for x in V if x<neg(x) and dot(x,x)==norm%7 and dot(q,x)==0]
 assert len(xx)==28
 ng=[{j for j,v in enumerate(xx)if j!=i and dot(u,v)in mp}for i,u in enumerate(xx)]
 cl=[]
 def bk(t,P,X):
  if not P and not X:cl.append(t);return
  y=max(P|X,key=lambda r:len(P&ng[r]))
  for j in sorted(P-ng[y]):
   bk(t+[j],P&ng[j],X&ng[j]);P.remove(j);X.add(j)
 bk([0],set(ng[0]),set());sizes=Counter(map(len,cl))
 assert sizes==({4:24,7:2}if s==24 else{3:3,4:8,5:45,7:2})
 # Canonical switching/permutation for the <=5 templates, including 0 edges.
 pats=set()
 for z in cl:
  G=[[mp[dot(xx[a],xx[b])]for b in z]for a in z]
  if len(z)==7:
   sig=[1]+[G[0][k]//lam for k in range(1,7)]
   assert all(sig[k]*sig[j]*G[k][j]==lam for k in range(7)for j in range(7))
   pats.add((7,None));continue
  ls=[(i,j)for i in range(len(z))for j in range(i)]
  key=min(tuple(sg[i]*sg[j]*G[a[i]][a[j]]for i,j in ls)
          for a in permutations(range(len(z)))for v in product((-1,1),repeat=len(z)-1)for sg in [(1,)+v])
  pats.add((len(z),key))
 def det(mat):
  a=[list(v)for v in mat];m=len(a);sign=1;p=1
  if not m:return 1
  for k in range(m-1):
   i=next((i for i in range(k,m)if a[i][k]),None)
   if i is None:return 0
   if i!=k:a[i],a[k]=a[k],a[i];sign=-sign
   d=a[k][k]
   for i in range(k+1,m):
    for j in range(k+1,m):
     u=d*a[i][j]-a[i][k]*a[k][j];assert u%p==0;a[i][j]=u//p
   p=d
  return sign*a[-1][-1]
 out=set()
 for sz,key in pats:
  if key is None:
   # Every actual center becomes mutually lam after switching; only total cap.
   for m in product(range(cap+1),repeat=7):
    k=sum(m)
    if k>cap:continue
    d=sum(v*(v-1)//2 for v in m);out.add((k,d,k*(k-1)//2-d,0))
   continue
  G=[[lam]*sz for i in range(sz)];it=iter(key)
  for i in range(sz):
   for j in range(i):G[i][j]=G[j][i]=next(it)
  coh=[]
  for h in range(1,sz+1):
   for id in combinations(range(sz),h):
    signs=[1]+[G[id[0]][j]//lam for j in id[1:]]
    if all(abs(a)==1 for a in signs)and all(signs[i]*signs[j]*G[k][l]==lam
       for i,k in enumerate(id)for j,l in enumerate(id[:i])):coh.append(set(id))
  coh=[g for g in coh if not any(g<v for v in coh)]
  @lru_cache(None)
  def pd(m):
   ix=[i for i,j in enumerate(m)if j]
   if not ix:return True
   for i in ix:
    h=list(m);h[i]=0
    if not pd(tuple(h)):return False
   return det([[cost*(i==j)+G[i][j]*m[j]for j in ix]for i in ix])>=0
  for m in product(range(cap+1),repeat=sz):
   if any(sum(m[i]for i in g)>cap for g in coh)or not pd(m):continue
   k=sum(m);d=sum(v*(v-1)//2 for v in m)
   e=sum(m[i]*m[j]for i in range(sz)for j in range(i)if abs(G[i][j])==-lam)
   out.add((k,d,e,k*(k-1)//2-d-e))
 bounds=tuple(max(v[i]for v in out)for i in range(4))+(max(d+e for k,d,e,j in out),)
 print(s,len(xx),sorted(sizes.items()),len(pats),len(out),bounds)
 return out,bounds
if __name__=='__main__':
 x,b=solve(24);y,c=solve(22)
 assert b[:4]==(8,12,12,16) and b[4]<=15
 assert c==(12,21,40,27,51)
 print('PASS')

 assert max(n for n,d,e,j in x if d+e==0)==2
 assert max(n for n,d,e,j in y if j==0)==10
 assert max(n+d for n,d,e,j in y)==29 and max(d+e-n for n,d,e,j in y)==40
 print('PASS additional 2/10/29/40')

 from fractions import Fraction
 assert max(Fraction(n-10,j)for n,d,e,j in y if n>10)==Fraction(1,4)

from itertools import product
from collections import Counter
from functools import lru_cache
def finite_centers(cost,allowed):
 dot=lambda v,w:sum(a*b*c for a,b,c in zip(v,w,(1,1,1,3)))%7
 V=list(product(range(7),repeat=4));q=next(x for x in V if dot(x,x)==cost%7);norm=(18-cost*pow(4,-1,7))%7
 xx=[x for x in V if x<tuple(-v%7 for v in x)and dot(x,x)==norm and dot(x,q)==0];n=len(xx)
 vv={(i%7)for a in allowed for i in (a,-a)}
 adj=[{j for j,y in enumerate(xx)if j!=i and dot(x,y)in vv}for i,x in enumerate(xx)]
 cl=[]
 def scan(l,P,X):
  if not P and not X:cl.append(tuple(l));return
  w=max(P|X,key=lambda k:len(P&adj[k]))
  for i in sorted(P-adj[w]):
   scan(l+[i],P&adj[i],X&adj[i]);P.remove(i);X.add(i)
 scan([],set(range(n)),set())
 print(cost,n,len(adj[0]),Counter(map(len,cl)))
 return xx,adj,cl
x,adj,c=finite_centers(20,[2,3]);
assert Counter(map(len,c))=={3:28,4:56}
print('PASS 28 true residue candidates; independence 4')
