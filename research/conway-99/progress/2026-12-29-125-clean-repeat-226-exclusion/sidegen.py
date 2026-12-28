from anchor import *
from itertools import combinations_with_replacement
from gen import reps
def side(a,p,q,r,md,which=0,cap=None):
 cs,b,raw,sz=md;K=len(sz)-5;A=graph(a,p,q,r) if K==12 else [2,1,8,4]+[0]*6
 st=K+1+which
 opts=set(m for t,m,z in raw if t==st)
 demand=[(2 if j<4 else 4-(A[j]&896).bit_count() if j<7 else 0) for j in range(K)] if which==0 else [(2 if j<4 else 4-(A[j]&112).bit_count() if 7<=j<10 else 0)for j in range(K)]
 for j in range(4): demand[j]-=(A[j]>>10).bit_count()
 avail=[k for k,x in enumerate(demand)if x and k<10]
 # signed A-neighbor cap at C is private count−1 for its corresponding mother
 cap=[ ((A[j]&(112 if which==0 else 896)).bit_count()-1) for j in range(10,K)]
 # residual codegree upper between every pair in S
 pairs=list(combinations(range(K),2));qmat=[2-(A[j]>>k&1)-(A[j]&A[k]).bit_count() for j,k in pairs]
 indices={m:[i for i,(j,k)in enumerate(pairs)if m>>j&1 and m>>k&1]for m in opts}
 groups=[]
 for x in range(4):
  opt=sorted(m for m in opts if m>>x&1)
  g=[]
  for t in combinations_with_replacement(opt,demand[x]):
   if any((m&n).bit_count()>2 for m,n in combinations(t,2)):continue
   v=[sum(m>>u&1 for m in t)for u in range(K)]
   w=Counter(i for m in t for i in indices[m]);g.append((t,v,w))
  groups.append(g)
 # fixed selected vertices obey same-shore independence, pair codegree bound2 globally
 def rec(j,tr,dm,cp,cm):
  if j==4:
   if not any(dm[u]for u in avail):yield tuple(tr)
   return
  for t,v,w in groups[j]:
   if any(v[u]>dm[u] for u in avail) or any(v[u+10]>cp[u]for u in range(K-10)) or any(n>cm[i]for i,n in w.items()):continue
   if any((m&n).bit_count()>2 for m in tr for n in t):continue
   new=cm.copy()
   for i,n in w.items():new[i]-=n
   yield from rec(j+1,tr+t,[x-y for x,y in zip(dm,v)], [x-v[10+j] for j,x in enumerate(cp)],new)
 return rec(0,(),demand,cap,qmat)
if __name__=='__main__':
 import json,sys
 for r in [0,1,2]:
  oo=reps(r);d=[]
  for g in map(json.loads,open('result-%d.jsonl'%r)):
   if g[1]!='open':continue
   j=g[0];(a,p,q),w=oo[j];md=model(a,p,q,r,2)
   cc=[sum(1 for t in side(a,p,q,r,md,k))for k in (0,1)]
   print(r,j,cc,flush=True)
