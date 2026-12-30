"""Twelve sites in any SRG(99,14,1,2) whose adjacency column is even. No realization assumed."""
from itertools import combinations_with_replacement,permutations,product
from functools import lru_cache
from collections import Counter
import sys,json
NN=12
@lru_cache(None)
def cycles(n,low=3):
 if not n:return ((),)
 return tuple((k,)+tt for k in range(low,n+1)for tt in cycles(n-k,k))
def pairs(h):return [(i,j)for i in range(h)for j in range(i,h)]
def maps(h,j6): 
 pr=pairs(h);pid={p:i for i,p in enumerate(pr)};ms=[]
 for perm in permutations(range(h)):
  if j6 and perm[-1]!=h-1:continue
  ms.append(tuple(pid[tuple(sorted((perm[i],perm[j])))] for i,j in pr))
 return ms
def kernels(degs,need):
 p=pairs(len(degs));deg=list(degs);tf=[];mm=maps(len(degs),int(6 in degs))
 def rec(k,lb):
  if lb>need:return
  if k==len(p):
   if any(deg):return
   T=tuple(tf)
   if any(tuple(T[i]for i in m)<T for m in mm):return
   yield T,[m for m in mm if tuple(T[i]for i in m)==T];return
  i,j=p[k];a=2 if i==j else 1
  for u in range(1+min(deg[i]//a,deg[j])):
   deg[i]-=u;deg[j]-=u;tf.append(u)
   if j+1<len(deg) or not deg[i]:yield from rec(k+1,lb+(2*u if i==j else max(0,u-1)))
   tf.pop();deg[i]+=u;deg[j]+=u
 yield from rec(0,0)
@lru_cache(None)
def part(k,n,lo,first):
 if not k:return ((),)if not n else ()
 return tuple((t,)+tail for t in range(lo,n//k+1) for tail in part(k-1,n-t,max(t,1)if first else t,False))
def lengths(mult,aut,loops,s):
 b=len(mult);ts=[];lb=[2*k if l else max(0,k-1)for k,l in zip(mult,loops)]
 def rec(j,rem):
  if j==b:
   F=tuple(ts)
   if any(tuple(F[i]for i in m)<F for m in aut):return
   for c in cycles(rem):yield F,c
   return
  z=mult[j];end=rem-sum(lb[j+1:]);lo=2 if loops[j]else 0
  for n in range(lb[j],min(end,rem if z else 0)+1):
   for tt in part(z,n,lo,lo==0):
    ts.append(tt);yield from rec(j+1,rem-n);ts.pop()
 yield from rec(0,s)
def actual(h,F,C):
 n=h;es=[]
 for (i,j),tt in zip(pairs(h),F):
  for t in tt:
   vs=[i,*range(n,n+t),j];n+=t;es.extend(zip(vs,vs[1:]))
 for c in C:
  es.extend((n+i,n+(i+1)%c)for i in range(c));n+=c
 A=[0]*12
 for x,y in es:
  assert x!=y and not A[x]>>y&1;A[x]|=1<<y;A[y]|=1<<x
 return A
def possible(A):
 u=[x.bit_count()//2 for x in A];e=sum(u)
 for x in range(12):
  if any((A[x]&A[y]).bit_count()>2-((A[x]>>y)&1)for y in range(x)):return False
  if sum(u[y]-1 for y in range(12)if A[x]>>y&1)>4-u[x]:return False
 h4=u.count(2);h6=u.count(3)
 if h4+3*h6>12-e//4:return False
 return True
def enum():
 for j in range(2):
  for b in range(13-j):
   if 4*b+7*j>24:continue
   h=j+b;ds=[4]*b+[6]*j
   for s in range(13-h):
    e=2*b+3*j+s
    if e%4 or 2*s<2*b+5*j or b+3*j>12-e//4:continue
    for K,au in kernels(ds,s):
     for F,c in lengths(K,au,[x==y for x,y in pairs(h)],s):
      A=actual(h,F,c);assert sorted(x.bit_count() for x in A)==sorted(ds+[2]*s+[0]*(12-h-s))
      if possible(A):yield e,j,b,s,A
if __name__=='__main__':
 cc=Counter();out=[]
 for e,j,b,s,A in enum():cc[e,j,b,s]+=1;out.append([e,j,b,s,A])
 print('TOTAL',len(out),sorted(cc.items()),flush=True)
 if len(sys.argv)>1:open(sys.argv[1],'w').write(json.dumps(out,separators=(',',':'))+'\n')
