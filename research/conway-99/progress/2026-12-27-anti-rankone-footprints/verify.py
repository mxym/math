"""Finite checks for the rank-one footprint classification, including actual smaller SRGs."""
from itertools import combinations, permutations
from collections import Counter
def graph(n,r):
 v=list(combinations(range(n),r));return [[int(not set(p)&set(q))for q in v]for p in v]
def witness(A,X,O,f,eigens):
 n=len(A);assert all(A[O[i]][O[j]]==A[O[f[i]]][O[f[j]]]for i in range(len(O))for j in range(len(O)))
 ds=[([A[y][x]-A[O[f[i]]][x]for x in X],i)for i,y in enumerate(O)if i<f[i]]
 v=next(row for row,i in ds if any(row));eff=[(r,i)for r,i in ds if any(r)];assert all(r==v or r==[-t for t in v]for r,i in eff)
 k=v.count(1);l=len(eff);assert k==v.count(-1)
 g=[0]*len(O)
 for r,i in eff:g[i]=1 if r==v else -1;g[f[i]]=-g[i]
 gg=[sum(A[x][o]*y for o,y in zip(O,g))for x in X];vv=[sum(A[o][x]*y for x,y in zip(X,v))for o in O]
 assert gg==[l*y for y in v]and vv==[k*y for y in g]
 beta=sum(A[X[v.index(1)]][x]*w for x,w in zip(X,v));gamma=sum(A[O[g.index(1)]][o]*w for o,w in zip(O,g))
 assert all(sum(A[x][j]*w for j,w in zip(X,v))==beta*_v for x,_v in zip(X,v))
 assert all(sum(A[x][j]*w for j,w in zip(O,g))==gamma*_v for x,_v in zip(O,g))
 r,s=eigens;assert beta+gamma==r+s and k*l==(r-beta)*(beta-s)
 return k,l
def run():
 out=[(k,l)for k in range(1,100)for l in range(1,100)for b in range(-3,3)
      if k*l==(3-b)*(4+b) and (min(k,l)==1 or max(k,l)<=2) and (k!=1 or b in(-1,0))and(l!=1 or -1-b in(-1,0))]
 assert set(out)=={(1,12),(12,1)} and 14*(126-116)>=128>14*(126-117)
 A=graph(5,2);n=len(A);got=Counter()
 for i,j in combinations(range(n),2):
  X=[x for x in range(n)if x not in(i,j)and A[x][i]!=A[x][j]];O=[x for x in range(n)if x not in X];f=list(range(len(O)));u,v=O.index(i),O.index(j);f[u],f[v]=v,u
  got[witness(A,X,O,f,(1,-2))]+=1
  # Interchange which two coordinates are regarded as physical; swap the equal-size private shores of their neighbors
  # using an ambient automorphism of the Petersen graph interchanging i and j and fixing the remaining partition setwise.
  pts=list(combinations(range(5),2))
  for perm in permutations(range(5)):
   q=[pts.index(tuple(sorted(perm[a]for a in p)))for p in pts]
   if q[i]!=j or q[j]!=i or any(q[q[x]]!=x for x in range(n)):continue
   X2=[i,j];O2=[x for x in range(n)if x not in X2];f2=[O2.index(q[x])for x in O2]
   got[witness(A,X2,O2,f2,(1,-2))]+=1;break
 assert got=={(2,1):45,(1,2):45};print('PASS target {(1,12),(12,1)}, Petersen checks',got)
if __name__=='__main__':run()