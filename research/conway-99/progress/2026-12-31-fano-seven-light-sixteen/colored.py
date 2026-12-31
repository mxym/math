import sys,json,itertools as I
def canon(row):
 g,i,j,n,ma,s,L=row;m=len(s);ncol=14+m;V=14+4*m;A=[0]*V
 def edge(u,v):A[u]|=1<<v; A[v]|=1<<u
 for u,v in ma:edge(u+m,v+m)
 for i,ss in enumerate(s):
  for t in range(14):
   if ss>>t&1:edge(i,m+t)
  for r,(u,v)in enumerate(L[i]):k=ncol+3*i+r;edge(i,k);edge(m+u,k);edge(m+v,k)
 def co(groups):
  while 1:
   gs=[];ms=[sum(1<<v for v in q)for q in groups]
   for q in groups:
    klass={}
    for v in q:klass.setdefault(tuple((A[v]&m).bit_count()for m in ms),[]).append(v)
    gs+= [klass[k]for k in sorted(klass)]
   if len(gs)==len(groups):break
   groups=gs
  if all(len(q)==1 for q in groups):
   p=[q[0]for q in groups];return tuple(sum(1<<j for j,v in enumerate(p)if A[u]>>v&1)for u in p)
  _,i=min((len(q),i)for i,q in enumerate(groups)if len(q)>1);q=groups[i]
  return min(co(groups[:i]+[[t],[v for v in q if v!=t]]+groups[i+1:])for t in q)
 return co([list(range(m)),list(range(m,ncol)),list(range(ncol,V))])
seen=set();n=0
for ln in sys.stdin:
 c=canon(json.loads(ln));n+=1
 if c not in seen:print(ln,end='');seen.add(c)
print(n,len(seen),file=sys.stderr)
