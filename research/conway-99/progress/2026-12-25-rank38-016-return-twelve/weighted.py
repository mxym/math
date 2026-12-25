"""Auxiliary catalogue of feasible mod-7 Cayley--Menger component signatures."""
from itertools import combinations
from collections import defaultdict


def rank(a):
 a=[list(x)for x in a];r=0
 for j in range(len(a[0])):
  p=next((i for i in range(r,len(a))if a[i][j]%7),None)
  if p is None:continue
  a[r],a[p]=a[p],a[r];u=pow(int(a[r][j])%7,-1,7);a[r]=[x*u%7 for x in a[r]]
  for i in range(len(a)):
   if i!=r and a[i][j]%7:
    v=a[i][j];a[i]=[(x-v*y)%7 for x,y in zip(a[i],a[r])]
  r+=1
 return r

def check(H):
 n=len(H);r=rank(H);b=rank([x+[1]for x in H])
 if b>r:return r,None
 for s in range(7):
  B=[x+[1] for x in H]+[[1]*n+[s]]
  if rank(B)==r:return r,s
 assert False

def canonical(n,E):
 A=[0]*n
 for i,j in E:A[i]|=1<<j;A[j]|=1<<i
 def refine(P):
  while True:
   q=[]
   for S in P:
    G=defaultdict(list)
    for i in S:G[tuple((A[i]&sum(1<<j for j in T)).bit_count()for T in P)].append(i)
    q.extend(tuple(G[t])for t in sorted(G))
   if len(q)==len(P):return q
   P=q
 def visit(P):
  P=refine(P);k=next((t for t,T in enumerate(P)if len(T)>1),None)
  if k is None:
   v=[S[0]for S in P];return tuple((i,j)for i in range(n)for j in range(i)if A[v[i]]>>v[j]&1)
  T=P[k];candidates=[];seen=[]
  for i in T:
   if any((A[i]^A[j])&~((1<<i)|(1<<j))==0 for j in seen):continue
   seen.append(i)
   candidates.append(visit(P[:k]+[(i,),tuple(j for j in T if j!=i)]+P[k+1:]))
  return min(candidates)
 return visit([tuple(range(n))])

def generate():
 yield (1,0,0,1,1);trees={()}
 for n in range(2,11):
  trees={canonical(n,(*T,(n-1,i)))for T in trees for i in range(n-1)}
  current=trees;allsets=set(current)
  for level in range(n,10):
   todo=set()
   for T in current:
    es=set(T)
    for i in range(n):
     for j in range(i):
      if(i,j)not in es:todo.add(canonical(n,(*T,(i,j))))
   allsets.update(todo);current=todo
  print('base',n,len(allsets),flush=True)
  for G in allsets:
   E=list(G);e=len(E)
   for f in range(min(2,e)+1):
    if e-f>7:continue
    for F in combinations(E,f):
     if len(set(sum((tuple(x)for x in F),())))<2*f:continue
     H=[[int(i==j)for j in range(n)]for i in range(n)]
     for a,b in E:H[a][b]=H[b][a]=1 if(a,b)in F else 2
     rr,s=check(H);yield n,e,f,rr,s

def possible(C,N,k7,k11):
 from functools import lru_cache
 @lru_cache(None)
 def fill(i,n,e,f):
  if not n:return {(0,0)} if not(e or f)else set()
  if n<0 or e<0 or f<0:return set()
  out=set()
  for j in range(i,len(C)):
   v,w,p,r,s=C[j]
   if v>n:break
   for a,b in fill(j,n-v,e-w,f-p):
    if a+r<=8:out.add((a+r,None if b is None or s is None else(b+s)%7))
  return out
 return sorted({r+(2 if s is None else int(s!=0))for r,s in fill(0,N,k7+k11,k7)})
