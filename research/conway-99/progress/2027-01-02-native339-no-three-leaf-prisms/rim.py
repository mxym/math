from itertools import permutations
import collections
from pathlib import Path
from itertools import combinations,product
from collections import Counter
import sys,json
from pathlib import Path
import gzip,base64,hashlib
HERE=Path(__file__).resolve().parent
def loadup(path):
 global gfor,orbit,ext,narrow,adds,arc,known,allowed
 sys.path.insert(0,str(path))
 from model import ext,narrow,adds
 from orbit import gfor,orbit
 data=gzip.decompress(base64.b64decode(''.join(f.read_text().strip()for f in sorted(path.glob('certificate-*.b64')))))
 assert hashlib.sha256(data).hexdigest()=='2ccfeae08724146303f7eb1cdcfdf14579df28ddd0d26988fb26b2cbc32ea4c9'
 cases=json.loads(data);arc={tuple(w):v[1]for w,k,v in cases if k=='role' and sum(m.bit_count()==1 for m in w)==2}
 known=list(sorted(arc));assert len(known)==7
 allowed=set().union(*(set(orbit(w))for w in known))
from functools import lru_cache
@lru_cache(None)
def before(L):
 g=gfor(L);e,D,Y,C=ext(g);assert narrow(g,e,D,Y,C)
 for layer in arc[tuple(L)]:
  for r,ls in layer.items():
   omit={m for m,_ in ls};D[int(r)]=[m for m in D[int(r)]if m not in omit]
 return g,e,D,Y,C

loadup(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else HERE.parent/'2027-01-02-native339-seven-frames')
F=sys.modules[__name__]
def add(g,m):
 return [h|(((m>>i)&1)<<len(g)) for i,h in enumerate(g)]+[m]
def valid(g):
 return all((a&b).bit_count()+((a>>j)&1)<=2 for i,a in enumerate(g) for j,b in enumerate(g[:i]))
@lru_cache(None)
def run0(i):
 L=F.known[i];R,e,D,Y,C=F.before(L);T=[(1<<i)|(3<<(6+2*i)) for i in range(6)]
 edges=[(a,(a+1)%6)for a in range(6)if sum((R[v]&T[(a+1)%6]).bit_count()for v in [a,6+2*a,7+2*a])==2]
 A=set(sum(([a,b]for a,b in edges),[]))
 a,b=next((a,b)for a,b in combinations(A,2) if a%2!=b%2 and sum((R[v]&T[b]).bit_count()for v in [a,6+2*a,7+2*a])==3)
 prism=T[a]|T[b];rung=[(x,y)for x in [a,6+2*a,7+2*a]for y in [b,6+2*b,7+2*b]if R[x]>>y&1]
 opts=[m for r,ds in D.items()for m in ds];dom=[[m for m in opts if m&prism==1<<x|1<<y]for x,y in rung]
 return R,e,D,Y,C,a,b,prism,dom
@lru_cache(None)
def kernel(i):
 R,e,D,Y,C,a,b,p,dom=run0(i);res=Counter();lst=[]
 for ms in product(*dom):
  res['all']+=1
  G=R
  for m in ms:G=add(G,m)
  if not valid(G):continue
  # three independent caps and exactly six distinct double contacts, blind to prism
  K=7<<18
  if any((m&K).bit_count()>=3 or ((m&K).bit_count()>=2 and m&p) for j,m in enumerate(G[:18])):continue
  cts=Counter(m&63 for m in ms);ep={k:x-cts[k]for k,x in e.items()}
  if min(ep.values())<0:continue
  msk=[(j,m&K)for j,m in enumerate(G) if (m&K).bit_count()==2]; six=[0,0,0];ks=[3<<18,5<<18,6<<18]
  for j,q in msk:six[ks.index(q)]+=1
  if max(six)>2:continue
  res['known']+=1
  ext=[]
  for r,ds in D.items():
   if not ep[r]:continue
   for m in ds:
    for h in range(7):
     if h.bit_count()==2 and m&p:continue
     u=m|(h<<18)
     if any((t&u).bit_count()+((u>>j)&1)>2 for j,t in enumerate(G)):continue
     if any((u>>j&1) and (u>>l&1) and (G[j]&G[l]).bit_count()+((G[j]>>l)&1)>=2 for j,l in combinations(range(21),2)):continue
     ext.append((r,u))
  if any(s<2 and not any(m&K==k for r,m in ext)for s,k in zip(six,ks)):continue
  if any(v>0 and not any(g==r for g,m in ext)for r,v in ep.items()):continue
  res['some']+=1;lst.append((p,G,ep,ext))
 return res,lst
