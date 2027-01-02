from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from atlas import *
from itertools import permutations
def hist(D):
 A=[bit((i,j))for i,j in combinations(range(8),2)if bc(D[i]&D[j])==1]
 B=[bit((i,j))for i,j in combinations(range(8,16),2)if bc(D[i]&D[j])==1]
 pairs={bit((i,j)):2-((D[i]>>j)&1)for i in range(8)for j in range(8,16)}
 R=[]
 for rr in permutations(B):
  H=[a|b for a,b in zip(A,rr)]
  if any(bc(D[i]&h)>1 for h in H for i in bits(h)):continue
  X=Counter(pairs)
  for h in H:
   for i,j in product(bits(h&255),bits(h>>8)):X[bit((i,8+j))]-=1
  if min(X.values())<0:continue
  X.update(H);X[0]=11;assert sum(X.values())==83;R.append((tuple(H),X))
 assert len(R)==1820;return R
def catalog():
 F,D,A,B=inputs();reg=hist(D);frest=[i for i in range(14)if i not in A]
 fm={i:j for j,i in enumerate(A+tuple(frest))};ff=[bit(fm[i]for i in range(u,u+7))for u in (0,7)]
 for b0,b in enumerate(B):
  drest=[i for i in range(16)if i not in b];dm={i:j for j,i in enumerate(b)};dm.update((i,j+14)for j,i in enumerate(drest))
  ds=[bit(dm[i]for i in range(u,u+8))for u in (0,8)];dmask=ds[0]|ds[1];fmask=ff[0]|ff[1]
  mc={};remap=lambda h:bit(dm[i]for i in bits(h))
  for h,x in reg:
   for q in x:
    if q not in mc:mc[q]=remap(q)
  hdict=[(tuple(mc[v]for v in h),{mc[q]:k for q,k in x.items()if k})for h,x in reg]
  for e in range(2):
   for ix,gr in enumerate(cross(F,D,A,b,e)):
    hi=[x for x in frest] # replace with union-local identifiers
    hi=[i for i in range(4,14)if bc(gr[i]&dmask)==4]
    blind=[i for i in range(14,26)if not gr[i]&fmask]
    if any(gr[i]>>j&1 for vv in (hi,blind)for i,j in combinations(vv,2)):continue
    q=Counter(gr[i]&dmask for i in range(4,14));active=[t for t,(_,X)in enumerate(hdict)if all(X.get(v,0)>=n for v,n in q.items())]
    if active:yield b0,e,ix,gr,ff,ds,hdict,active
if __name__=='__main__':
 import json,sys;from time import time
 arg=sys.argv[1];cnt=Counter();BID=set();regD={}
 with open(arg,'w') as out:
  for b,e,i,g,F,D,H,act in catalog():
   cnt[b,e]+=len(act);BID.add((b,e,i))
   if b not in regD:regD[b]={'F':F,'D':D,'H':[k for k,v in H]}
   out.write(json.dumps([b,e,i,g,act],separators=(',',':'))+'\n')
 Path(arg+'.reg').write_text(json.dumps(regD,separators=(',',':')))
 print('families',cnt,'board',Counter((b,e)for b,e,i in BID))

