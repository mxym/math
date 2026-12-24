
from itertools import combinations,combinations_with_replacement,product
from functools import cache
from collections import Counter
def forest(e):
 # Remove isolates. Generate all multisets of unlabelled trees by canonical free-tree strings.
 def canon(E):
  def tree(i,old):return '('+''.join(sorted(tree(j,i)for j in E[i]if j!=old))+')'
  return min(tree(i,-1)for i in range(len(E)))
 trees={1:{'()':((),)}}
 for n in range(2,e+2):
  T={}
  for g in trees[n-1].values():
   for i in range(n-1):
    H=list(map(list,g))+[[i]];H[i].append(n-1);T[canon(H)]=tuple(map(tuple,H))
  trees[n]=T
 TT=[g for n in range(2,e+2)for g in trees[n].values()]
 def dfs(L,start,need):
  if not need:yield tuple(L);return
  for j,t in enumerate(TT[start:],start):
   k=len(t)-1
   if k<=need:yield from dfs(L+[t],j,need-k)
 for ts in dfs([],0,e):
  G=[]
  for t in ts:
   off=len(G);G.extend(sum(1<<(j+off)for j in row)for row in t)
  yield tuple(G)
def bit(z):
 while z:
  q=z&-z;z-=q;yield q.bit_length()-1
def dual(P,N):
 np=len(P);n=np+len(N);root=tuple(P)+tuple(m<<np for m in N); pp=[i for i,m in enumerate(P)if m.bit_count()==2];nn=[j+np for j,m in enumerate(N)if m.bit_count()==2];E=[(x,y)for x in pp for y in nn]
 def ok(ed):
  return all((ed[i]&ed[j]).bit_count()<=2-((ed[i]>>j)&1)for i,j in combinations(range(n),2))
 def add(v,x,y):v[x]|=1<<y;v[y]|=1<<x
 def rec(k,A,F,L):
  nonlocal best
  best=max(best,L)
  if L+len(E)-k<=best:return
  x,y=E[k]; xx=tuple(bit(root[x])); yy=tuple(bit(root[y]))
  for s in [yy,yy[::-1]]:
   a=list(A);f=list(F)
   add(a,x,y)
   for u,v in zip(xx,s):add(a,u,v)
   for u,v in zip(xx,s[::-1]):add(f,u,v)
   for u in xx:add(f,u,y)
   for v in yy:add(f,x,v)
   if any(m&k for m,k in zip(a,f)) or not ok(a):continue
   rec(k+1,a,f,L+1)
  rec(k+1,A,F,L)
 best=0;rec(0,root,[0]*n,0)
 return best
for e in (2,3,4,5):
 A=list(forest(e));dist=Counter()
 for i,p in enumerate(A):
  for n in A[i:]:
   D=sum(v.bit_count()*(v.bit_count()-1)//2 for v in p+n)
   if D>29-5*e:continue
   dist[dual(p,n)]+=1
 print(e,len(A),sorted(dist.items()),flush=True)

