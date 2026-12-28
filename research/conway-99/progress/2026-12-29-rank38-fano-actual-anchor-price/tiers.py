from pathlib import Path
import runpy
from itertools import combinations
g=runpy.run_path(str(Path(__file__).resolve().with_name('survey.py')))
full=g['full'];geo=g['g']
def ip(u,v):return (geo['dot'](u[5],v[6])+u[8]*u[7]*v[7])%7
def coloring(xs, bad):
 # Edge when the two lines can coexist; color classes contain pairwise incompatible directions.
 # Use greedy DSATUR. Choice of coloring can affect strength, not validity.
 V=range(len(xs)); adj=[{j for j in V if i!=j and not bad(xs[i],xs[j])}for i in V]
 sat=[set()for _ in V];cs={};rem=set(V);cl=[]
 while rem:
  i=max(rem,key=lambda i:(len(sat[i]),len(adj[i]&rem),-i)); t=0
  while t in sat[i]:t+=1
  cs[i]=t;rem.remove(i)
  if len(cl)<=t:cl.append([])
  cl[t].append(i)
  for j in rem&adj[i]:sat[j].add(t)
 assert all(bad(xs[i],xs[j]) for c in cl for i,j in combinations(c,2))
 return len(cl),[sum(1<<j for j in nei)for nei in adj]
def clique(adj):
 best=0
 def expand(size,cand):
  nonlocal best
  if size+cand.bit_count()<=best:return
  pool=cand;so=[];cc=[];d=0
  while pool:
   t=pool;d+=1
   while t:
    a=t&-t;i=a.bit_length()-1;t-=a;pool-=a;t&=~adj[i]
    so.append(i);cc.append(d)
  for i,c in reversed(list(zip(so,cc))):
   if size+c<=best:return
   a=1<<i
   if cand&adj[i]:expand(size+1,cand&adj[i])
   else:best=max(best,size+1)
   cand-=a
 expand(0,(1<<len(adj))-1);return best

def price(u,v):
 i=ip(u,v)
 if i==0:return 9999
 j=(0,1,2,-4,4,-2,-1)[i]
 return (abs(j)==1)+sum(j*x*y<0 and sorted((abs(j),abs(x),abs(y)))==[2,2,4]for x,y in zip(u[4],v[4]))

# Independent caps on one physical vertex set: columns are paid with nothing, with one, or with at most one anchor-only ticket.
import json
out=[]
for n in [7,6]:
 for seed,rank in geo['anchors'](n):
  xs=full(seed,n);row={'n':n,'seed':seed}
  for u,vs in [(0,[v for v in xs if v[0]==0]),(1,[v for v in xs if v[0]==1]),(2,[v for v in xs if v[0]<=1])]:
   for t in [0,1,2]:
    def miss(x,y):
     if not ip(x,y):return True
     k=(0,1,2,-4,4,-2,-1)[ip(x,y)]
     if t==0:return False
     if t==2 and abs(k)==1:return True
     return any(k*a*b<0 and sorted((abs(k),abs(a),abs(b)))==[2,2,4]for a,b in zip(x[4],y[4]))
    ub,adj=coloring(vs,miss)
    row[f'u{u}t{t}']=clique(adj) if t==2 or t==1 or len(vs)<65 else ub
  print(row,flush=True);out.append(row)
path=Path(__file__).resolve().with_name('tiers.json');path.write_text(json.dumps(out,sort_keys=True))
