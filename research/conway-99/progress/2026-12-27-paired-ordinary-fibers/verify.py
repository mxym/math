"""Exact sanity check of the general two-eigenspace projection; no third-party packages."""
from itertools import combinations, permutations
from math import gcd
from collections import Counter
def rank(cols):
 piv={}
 for col in cols:
  v=list(col)
  for i,u in sorted(piv.items()):
   if not v[i]:continue
   w=v[i];s=u[i];v=[s*x-w*y for x,y in zip(v,u)];g=gcd(*v)
   if g>1:v=[z//g for z in v]
  if any(v):
   j=next(i for i,z in enumerate(v)if z);piv[j]=v
 return len(piv)
def run():
 pts=list(combinations(range(5),2));n=len(pts)
 A=[[int(not set(p)&set(q)) for q in pts]for p in pts]
 auto=set()
 for h in permutations(range(5)):
  auto.add(tuple(pts.index(tuple(sorted(h[i]for i in p)))for p in pts))
 assert len(auto)==120
 counts=Counter()
 def ev(U,lam):
  return len(U)-rank([[sum(a*b for a,b in zip(row,v))-lam*v[i] for i,row in enumerate(A)]for v in U])
 for no in (3,4,5):
  # One representative per ambient automorphism orbit of O.
  seen=set()
  for O in combinations(range(n),no):
   if O in seen:continue
   seen.update(tuple(sorted(f[i]for i in O))for f in auto)
   X=sorted(set(range(n))-set(O));U0=[[int(i==x)for i in range(n)]for x in X]
   ks={l:ev(U0,l)for l in (1,-2)};T=[[A[i][j]for j in O]for i in O]
   B=[[A[i][x]for x in X]for i in O]
   cf=tuple(range(no))
   for f in permutations(cf):
    if f==cf or any(f[f[i]]!=i for i in cf)or any(T[i][j]!=T[f[i]][f[j]]for i in cf for j in cf):continue
    counts['involutions']+=1
    ext=any(all(h[v]==O[f[i]]for i,v in enumerate(O))for h in auto)
    if not ext:counts['nonextending']+=1
    odd=[[row[j]-B[f[i]][j]for i,row in enumerate(B)]for j in range(len(X))]
    generic=[[row[j]-row[0]for row in B]for j in range(1,len(X))]
    for name,rows in [('odd',odd),('mixed',odd+generic)]:
     V=[]
     for g in rows:
      if rank(V+[g])==len(V):continue
      V.append(g);m=len(V);U=U0+[[0 if i in X else h[O.index(i)]for i in range(n)]for h in V]
      assert all(ev(U,l)==ks[l]+m for l in ks)
      counts[name]+=1
      if not ext and name=='odd':counts['nonextending_odd']+=1
      counts['max_m']=max(counts['max_m'],m)
 assert counts['max_m']>=3 and counts['nonextending_odd']>0
 print('PASS: exact paired true dimensions on Petersen graph',dict(counts))
if __name__=='__main__':run()