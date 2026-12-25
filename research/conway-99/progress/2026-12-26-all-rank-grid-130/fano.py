from anchor import *
from functools import lru_cache
R=range(7);W=[m for m in range(128)if m.bit_count()==4]
def solve(E,g,B,f,allf):
 zero=(0,0,0);L=[(t,j,z)for t,m in enumerate(B)for j,z in enumerate(m)]
 P=[(t,j,z)for t,j,z in L if dot(z,f)==1];N=[(t,j,z)for t,j,z in L if dot(z,f)==-1]
 assert len(P)==len(N)==7
 def supp(A,D):
  a=[]
  for t,j,z in A:
   l=[]
   for m in W:
    seen=Counter();ok=True
    for y,(v,k,w)in enumerate(D):
     if not(m>>y&1):continue
     if deg(E,v,w,t)<=0 or any(dot(v0,z)*dot(v0,w)==1 for v0 in allf):ok=False;break
     seen[v]+=1
    if not ok:continue
    for v in range(21):
     d=deg(E,t,z,v);rest=d-seen[v]
     if rest<0 or rest>sum((u!=j or v!=t)and not dot(x,f)and deg(E,v,x,t)>0 and all(dot(v0,z)*dot(v0,x)!=1 for v0 in allf) for u,x in enumerate(B[v])):break
    else:l.append(m)
   if not l:return
   a.append(l)
  return a
 nor=supp(P,N)
 if not nor:return False
 neu=supp(N,P)
 if not neu:return False
 ix=sorted(R,key=lambda i:len(nor[i]));nor=[nor[i]for i in ix]
 # All 7 distinct positive rows intersect exactly twice. Keep domains of each actual negative row.
 @lru_cache(None)
 def go(i,prev,cols):
  if i==7:return True
  for m in nor[i]:
   if any((m&u).bit_count()!=2 for u in prev):continue
   so=tuple(tuple(w for w in old if (w>>ix[i]&1)==(m>>j&1))for j,old in enumerate(cols))
   if all(so)and go(i+1,prev+(m,),so):return True
  return False
 return go(0,(),tuple(map(tuple,neu)))
