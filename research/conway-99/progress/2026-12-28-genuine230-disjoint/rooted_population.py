#!/usr/bin/env python3
"""One genuine 230: complete four-anchor mask populations and two true016 necessary projections."""
from itertools import combinations,product,permutations
from collections import Counter
def counts(j):
 E=((0,1),(2,3))[:j]; pm=[sum(1<<next(q for q in e if q!=i) for e in E if i in e) for i in range(4)]; pair=list(combinations(range(4),2));H=[k for k in range(16) if k.bit_count()>=3];d0=[2-((i,k) in E) for i,k in pair]
 auto=[p for p in permutations(range(4)) if {tuple(sorted((p[i],p[k]))) for i,k in E}==set(E)]; per=[[sum((1<<p[i]) for i in range(4) if k>>i&1) for k in range(16)] for p in auto];seen=set()
 for hi in product(range(3),repeat=5):
  if sum(hi)>4:continue
  l=[sum(h for h,k in zip(hi,H) if k>>i&k>>z&1) for i,z in pair]
  ranges=[range(max(h,0 if (i,z) in E else pm[i].bit_count()+pm[z].bit_count()),d0[a]+1) if (i,z) not in E else range(1,2) for a,((i,z),h) in enumerate(zip(pair,l))]
  for nc in product(*ranges):
   if any(h<c for h,c in zip(nc,l)):continue
   n=[0]*16
   for h,k in zip(hi,H):n[k]=h
   for (i,z),h,t in zip(pair,l,nc):n[(1<<i)|(1<<z)]=t-h
   for i in range(4):n[1<<i]=8+pm[i].bit_count()-sum(v for k,v in enumerate(n) if k>>i&1)
   n[0]=26-sum(n)
   if min(n)<0:continue
   tt=min(tuple(n[k] for k in t) for t in per)
   if tt not in seen:seen.add(tt);yield tt
def population(j,n):
 E=((0,1),(2,3))[:j];pm=[sum(1<<next(q for q in e if q!=i) for e in E if i in e) for i in range(4)];pair=list(combinations(range(4),2));H=[k for k in range(16) if k.bit_count()>=3]; pairZ=[2-int((a,b) in E)-sum(t for k,t in enumerate(n) if (k>>a)&(k>>b)&1) for a,b in pair]
 for hi in (product(range(3),repeat=5) if j==0 else [[0]*5]):
  if sum(hi)>4:continue
  z=[0]*16
  for h,k in zip(hi,H):z[k]=h
  for (a,b),q in zip(pair,pairZ):z[(1<<a)|(1<<b)]=q-sum(t for k,t in zip(H,hi) if (k>>a)&(k>>b)&1)
  for a in range(4):z[1<<a]=6-2*pm[a].bit_count()-sum(t for k,t in enumerate(z) if k>>a&1)
  z[0]=69-sum(z)
  if min(z)<0:continue
  if any((n[s]+z[s])>1 and s.bit_count()>2 for s in range(16)):continue
  if any((p&q).bit_count()>2 for p,q in combinations((s for s in range(16) if n[s]+z[s]),2)):continue
  yield tuple(z)
from collections import Counter,defaultdict
from itertools import combinations, permutations,product
from functools import lru_cache
import runpy
from pathlib import Path
native_rows=(53,77,83,106,154,166,169,212)
nn=[r<<8 for r in native_rows]+[sum((r>>i&1)<<j for j,r in enumerate(native_rows)) for i in range(8)]
auts=[]
idx={r:i+8 for i,r in enumerate(nn[8:])}
for pp in permutations(range(8)):
    rr=[sum(((v>>i)&1)<<pp[i] for i in range(8)) for v in nn[8:]]
    if all(v in idx for v in rr):auts.append(pp+tuple(idx[v] for v in rr))
word=[]
for k in range(3):
    for A,B in product(combinations(range(8),k),combinations(range(8,16),k)):
        S=A+B;M=sum(1<<i for i in S)
        if any((nn[i]&M).bit_count()>2-((M>>i)&1) for i in range(16)):continue
        if any((nn[i]&nn[j]).bit_count()>1-((nn[i]>>j)&1) for i,j in combinations(S,2)):continue
        word.append(M)
assert all(any((nn[i]&nn[j]).bit_count()>=2 for i,j in combinations(t,2)) for side in (range(8),range(8,16)) for t in combinations(side,3))
assert len(auts)==8 and len(word)==113
assert all(((nn[u]>>v)&1)==((nn[p[u]]>>p[v])&1) for p in auts for u in range(16) for v in range(16))
def transform(t,p):return tuple(t[sum((1<<p[i]) for i in range(4) if S>>i&1)] for S in range(16))
@lru_cache(maxsize=None)
def decks(E,sign):
 P=range(4);E=set(E);adj=[sum(1<<q for q in P if tuple(sorted((p,q))) in E) for p in P]
 nat=[i for i in P if sign[i]];ext=[i for i in P if not sign[i]];out=set()
 def get(i,loc):
  if i<len(nat):
   p=nat[i]
   for u in (range(8) if sign[p]>0 else range(8,16)):
    if u not in loc and all((nn[u]>>v&1)==(adj[p]>>h&1) for h,v in zip(nat,loc)):get(i+1,loc+(u,))
   return
  if any(tuple(a[u] for u in loc)<loc for a in auts):return
  pools=[[w for w in word if all((w>>u&1)==(adj[p]>>h&1) for h,u in zip(nat,loc))] for p in ext]
  for xs in product(*pools):
   if any((x&y).bit_count()>2-(adj[p]>>q&1) for (p,x),(q,y) in combinations(zip(ext,xs),2)):continue
   masks=[0]*16
   for p,u in zip(nat,loc):
    for v in range(16):masks[v]|=((nn[u]>>v)&1)<<p
   for p,w in zip(ext,xs):
    for v in range(16):masks[v]|=((w>>v)&1)<<p
   F=[0]*32
   for v,k in enumerate(masks):
    if v not in loc:F[k+16*(v>=8)]+=1
   out.add(tuple(F))
 get(0,())
 return out
def possible(E,n,z,need_types=False):
 P=range(4)
 stems=[-1-sum(tuple(sorted((i,k))) in E for k in (0,1)) for i in (2,3)]
 outcomes=set()
 demanded=tuple((1-(s&3).bit_count())*n[s]-(s&3).bit_count()*z[s] for s in range(16))
 for t in product(*[[(a,b) for a in (-1,0) for b in (-1,0) if a+b==v] for v in stems]):
  f=(1,1,t[0][0],t[1][0]);g=(1,1,t[0][1],t[1][1])
  if f>g:continue
  a=decks(tuple(E),f);b=decks(tuple(E),g)
  D=defaultdict(list)
  for x in b:D[tuple(x[i]-x[i+16] for i in range(16))].append(x)
  for x in a:
   k=tuple(v-(x[i]-x[i+16]) for i,v in enumerate(demanded))
   for y in D.get(k,()):
    ok=True;op=agr=0
    for i in range(16):
     t=(i&3).bit_count();xp,xn,yp,yn=x[i],x[i+16],y[i],y[i+16]
     if t==0:
      if xp<yn or yp<xn or xn+yn>z[i]:ok=False;break
      op+=xn+yn
     elif t==1:
      if xp or yp:ok=False;break
     else:
      if xp or yp or min(xn,yn)<z[i]:ok=False;break
      agr+=z[i]
    if not ok:continue
    agr+=sum(i==j==-1 for i,j in zip(f,g))
    if agr!=op or agr>2:continue
    outcomes.add(agr)
  if outcomes and not need_types:return True
 return outcomes if need_types else False
if __name__=='__main__':
 import argparse,json
 ap=argparse.ArgumentParser();ap.add_argument('--dump',type=Path);args=ap.parse_args();out={}
 for j in range(3):
  E=((0,1),(2,3))[:j];ct=Counter();r=[]
  for n in counts(j):
   for z in population(j,n):
    ct['all']+=1;alive=set()
    for a,b in combinations(range(4),2):
     if (a,b) in E:continue
     p=(a,b,*sorted(set(range(4))-{a,b}));eq=tuple(sorted(tuple(sorted((p.index(x),p.index(y)))) for x,y in E))
     alive.update((a,b,i) for i in possible(eq,transform(n,p),transform(z,p),True))
    if alive:ct['eligible']+=1
    for a,b,i in alive:
     if i==0:assert j<=1 and 2<=n[0]<=4-j
    r.append([list(n),list(z),[list(v) for v in sorted(alive)]])
  assert (ct['all'],ct['eligible'])==[(148,94),(43,26),(1,1)][j];out[str(j)]=r
  print('PASS j',j,dict(ct), 'all surviving root slots',sum(len(v[2]) for v in r))
 if args.dump:args.dump.write_text(json.dumps(out,separators=(',',':'))+'\n')

