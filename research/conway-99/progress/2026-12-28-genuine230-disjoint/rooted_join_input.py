from pathlib import Path
from functools import lru_cache
from itertools import combinations,product
from collections import defaultdict,Counter
import runpy,json
RP=runpy.run_path(str(Path(__file__).with_name('rooted_population.py')))
nn,wo,auts=RP['nn'],RP['word'],RP['auts']
@lru_cache(maxsize=None)
def decomp(E,sign):
 P=range(4);E=set(E);adj=[sum(1<<q for q in P if tuple(sorted((p,q))) in E) for p in P]
 nat=[i for i in P if sign[i]];ext=[i for i in P if not sign[i]];out=defaultdict(list)
 def get(i,loc):
  if i<len(nat):
   p=nat[i]
   for u in (range(8) if sign[p]>0 else range(8,16)):
    if u not in loc and all((nn[u]>>v&1)==(adj[p]>>h&1) for h,v in zip(nat,loc)):get(i+1,loc+(u,))
   return
  if any(tuple(a[u] for u in loc)<loc for a in auts):return
  pools=[[w for w in wo if all((w>>u&1)==(adj[p]>>h&1) for h,u in zip(nat,loc))] for p in ext]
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
   out[tuple(F)].append((tuple(loc[nat.index(i)] if i in nat else -1 for i in P),tuple(masks)))
 get(0,())
 return out

dc=decomp
pop=json.loads(Path(__file__).with_name('rooted_population.json').read_text())
reg={};bl=[];combo=[];meta=[]
def group(E,f):
 key=(E,f)
 if key not in reg:
  reg[key]={}
  for hist,sub in dc(E,f).items():
   reg[key][hist]=len(bl); bl.append((f,sub))
 return reg[key]
def tr(t,p):return RP['transform'](t,p)
for j in range(3):
 E=((0,1),(2,3))[:j]
 for ix,(n,z,alive) in enumerate(pop[str(j)]):
  for a,b,k0 in alive:
   p=(a,b,*sorted(set(range(4))-{a,b}))
   if '--reverse' in __import__('sys').argv:p=(p[1],p[0],p[3],p[2])
   ee=tuple(sorted(tuple(sorted((p.index(x),p.index(y)))) for x,y in E))
   n0=tr(n,p);z0=tr(z,p);kt=(j,ix,a,b,k0);cc=[]
   demands=tuple((1-(s&3).bit_count())*n0[s]-(s&3).bit_count()*z0[s] for s in range(16))
   stems=[-1-sum(tuple(sorted((i,k))) in ee for k in (0,1)) for i in (2,3)]
   for t in product(*[[(h,k) for h in (-1,0) for k in (-1,0) if h+k==v] for v in stems]):
    f=(1,1,t[0][0],t[1][0]);g=(1,1,t[0][1],t[1][1])
    if f>g:continue
    A=group(ee,f);B=group(ee,g);D=defaultdict(list)
    for y in B:D[tuple(y[i]-y[i+16] for i in range(16))].append(y)
    for x in A:
     key=tuple(v-(x[i]-x[i+16]) for i,v in enumerate(demands))
     for y in D.get(key,()):
      op=agr=0;ok=True
      for i in range(16):
       tx=(i&3).bit_count();xp,xn,yp,yn=x[i],x[i+16],y[i],y[i+16]
       if tx==0:
        if xp<yn or yp<xn or xn+yn>z0[i]:ok=False;break
        op+=xn+yn
       elif tx==1:
        if xp or yp:ok=False;break
       else:
        if xp or yp or min(xn,yn)<z0[i]:ok=False;break
        agr+=z0[i]
      if not ok:continue
      agr+=sum(i==v==-1 for i,v in zip(f,g))
      if op!=k0 or agr!=k0:continue
      cc.append((A[x],B[y]))
   assert cc
   ecode=sum(1<<k for k,(a,b) in enumerate(combinations(range(4),2)) if (a,b) in ee)
   meta.append((kt,ecode,n0,z0,cc))
if __name__=='__main__':
 import sys
 print(16,*nn);print(len(wo),*wo)
 print(len(bl))
 for f,sub in bl:
  print(*f,len(sub))
  for loc,m in sub:print(*loc,*m)
 print(len(meta))
 for row,e,n,z,c in meta:
  print(*row,e,*n,*z,len(c),*(k for r in c for k in r))
 print('board banks',len(bl),'actual',sum(len(s) for f,s in bl),'tasks',len(meta),'rep hist pairs',sum(len(c) for t,e,n,z,c in meta),'board product',sum(len(bl[a][1])*len(bl[b][1]) for t,e,n,z,c in meta for a,b in c),file=sys.stderr)

