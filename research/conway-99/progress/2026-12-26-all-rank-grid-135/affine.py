from itertools import permutations,product
from functools import lru_cache
from pathlib import Path
D=[1,3,4,5];V=range(9);I=tuple(V)
def add(x,y,k=1):return ((x//3+k*(y//3))%3)*3+(x%3+k*(y%3))%3
def row(x,d):return [x//3,x%3,(x//3-x%3)%3,(x//3+x%3)%3][d]
def direct(x,y):return next(i for i in range(4)if row(x,i)==row(y,i))
O=[(a,b)for a in range(4)for b in range(4)if a!=b and (b==1 if a==0 else (a,b)!=(1,0))]
M=[tuple(add(add(c,a,x//3),b,x%3)for x in V)for a in range(1,9)for b in range(1,9)if direct(0,a)!=direct(0,b)for c in V]
ID=M.index(I);Mi={p:i for i,p in enumerate(M)}
comp=[[Mi[tuple(p[y]for y in q)]for q in M]for p in M];inv=[Mi[tuple(p.index(x)for x in V)]for p in M]
dirf=[[direct(m[0],m[v])for v in D]for m in M]
sel={s:[i for i,m in enumerate(M)if tuple(dirf[i][k]for k in s)==(0,1)]for s in O}
def normal(data):
 l,m,n,x,y,z=data;ss=[0,l,m,n];F=[[ID]*4 for _ in range(4)]
 for i,j,k in [(1,2,x),(1,3,y),(2,3,z)]:F[i][j]=k;F[j][i]=inv[k]
 res=None
 for b in range(4):
  others=[p for p in range(4)if p!=b]
  for h in sel[O[ss[b]]]:
   dirs=[];G=[]
   for i in range(4):
    k=comp[h][F[i][b]];G.append(k);dirs.append(tuple(dirf[k][a]for a in O[ss[i]]))
   ss2=[(O.index(r)if r in O else -1)for r in dirs]
   if any(a<0 for a in ss2):continue
   for p in permutations(others):
    s=tuple(ss2[i]for i in p)
    if tuple(sorted(s))!=s:continue
    if res and s>res[:3]:continue
    a=s+tuple(comp[G[j]][comp[F[i][j]][inv[G[i]]]]for i,j in ((p[0],p[1]),(p[0],p[2]),(p[1],p[2])))
    if res is None or a<res:res=a
 return res
