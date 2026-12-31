from domain import *
from itertools import combinations_with_replacement as CR,permutations
def phases(a,b):
 labels,L,star,Qs,keys=make((a,b));(l,r),(v,w)=star; common=(l|r)&(v|w);N=range(len(labels));ns=(v|w)&~common
 def choices(t,mate):
  vv=v if t==l else w;ww=(v|w)^vv
  opts=[i for i in Qs[1] if not (i^t)&common]
  out=[]
  for ms in CR(sorted(opts),3):
   if any(ms.count(j)>Qs[1][j] for j in ms):continue
   if any(sum((m>>i)&1 for m in ms)!=1 for i in N if vv&ns&(1<<i)):continue
   uu=tuple(sum((m>>i)&1 for m in ms) for i in N if ww&ns&(1<<i))
   if max(uu,default=0)>1 or sum(uu)>2:continue
   out.append((ms,sum(uu)))
  return out
 left=choices(l,r);right=choices(r,l)
 out=set(tuple(s+t) for s,j in left for t,k in right if j+k<=2 and j*k==0 and all((s+t).count(h)<=Qs[1][h] for h in s+t))
 def ids(t):return [i for i in N if t>>i&1]
 # keep hands fixed, shared names already symmetric
 groups=[ids(z) for z in [v&ns,w&ns]];per=[]
 for t in product(*(permutations(g) for g in groups)):
  mp={i:j for s,r1 in zip(groups,t) for i,j in zip(s,r1)}
  per.append({m:mask(mp.get(i,i) for i in ids(m)) for m in Qs[1]})
 while out:
  s=min(out);yield s
  out-=set(tuple(sorted(p[m]for m in s[:3])+sorted(p[m]for m in s[3:])) for p in per)
def charts(s):
 a,b=s;labs,L,star,Qs,keys=make(s)
 for v in phases(a,b):
  groups=[0]+[1+i*3+j for i in range(3) for j in range(3) if v[i]&v[3+j]==0]
  seen=set()
  for h in groups:
   if h!=0:
    i,j=divmod(h-1,3)
    f=(v[i],v[3+j])
    if f in seen:continue
    seen.add(f)
   yield v,h
if __name__=='__main__':
 for s in [(2,0),(1,1),(1,0),(0,0)]:print(s,len(list(phases(*s))),len(list(charts(s))),flush=True)
