import dsgn
from collections import Counter
from itertools import combinations
def mat(L,edges):
 t=[set(dsgn.T[j])for j in L];adj=[set()for i in t]
 for i,j in edges:adj[i].add(j);adj[j].add(i)
 return [[-1 if i==j else 2-(j in adj[i])-len(adj[i]&adj[j])-len(t[i]&t[j])for j in range(8)]for i in range(8)]
def fac(cap,deg=2):
 d=[deg]*8;path=[]
 def rec(i):
  while i<8 and d[i]==0:i+=1
  if i==8:yield tuple(path);return
  n=d[i]
  poss=[j for j in range(i+1,8) if d[j] and cap[i][j]>0]
  sets=[]
  if n==1:sets=[(j,)for j in poss]
  elif n==2:sets=list(combinations(poss,2))+[(j,j)for j in poss if d[j]>=2 and cap[i][j]>=2]
  for s in sets:
   for j in s:d[j]-=1;path.append((i,j))
   d[i]=0;yield from rec(i+1);d[i]=n
   for j in s:d[j]+=1;path.pop()
 yield from rec(0)
def lines():
 for L in dsgn.designs()[0]:
  for a in dsgn.orbit(L)[2]:
   P=[tuple(L.index(p[i])for i in L)for p in dsgn.P if tuple(sorted(p[i]for i in L))==L]
   P=[p for p in P if tuple(sorted(tuple(sorted((p[i],p[j])))for i,j in a))==a]
   caps=mat(L,a);r=list(fac(caps));seen=set();out=[]
   for F in r:
    if F in seen:continue
    out.append(F);seen.update(tuple(sorted(tuple(sorted((p[i],p[j])))for i,j in F))for p in P)
   yield L,a,P,len(r),out
if __name__=='__main__':
 rows=list(lines());print([(len(p),n,len(fo))for l,a,p,n,fo in rows]);print('total',sum(len(fo)for l,a,p,n,fo in rows))
