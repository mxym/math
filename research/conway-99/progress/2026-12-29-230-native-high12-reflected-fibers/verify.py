"""Regenerate the 187 original-native profiles, then check the literal three-bit cut."""
from pathlib import Path
from collections import Counter
from itertools import combinations
import argparse,runpy,base64,gzip,json
a=argparse.ArgumentParser()
a.add_argument('--base',type=Path,default=Path(__file__).resolve().parent.parent/'2026-12-29-230-native-high12-clusters')
base=a.parse_args().base
parent=runpy.run_path(str(base/'verify.py'))
prices=json.loads(gzip.decompress(base64.b64decode((base/'prices-0.b64').read_bytes(),validate=True)))
assert len(prices)==99
assert 74+81-126==29<33 and 74+81-112-14==29<33 and 74+116-140-14==36<44
reject=[];kept=[];tri=0
for j,txt in enumerate(parent['pops'],1):
 n=list(map(int,txt));nr,nl,rs=parent['census'](n);assert (nr,nl,len(rs))==((1060,550,74),(886,499,83),(510,265,30))[j-1]
 nc=0
 for k,c in enumerate(rs):
  if f'{j}-{k}' in prices:continue
  hi=[(i,sg) for i in range(5)for sg in (0,1)if all(not t or (s>>i&1)==sg for s,t in enumerate(c))]; assert len(hi)==1
  h,sg=hi[0]; low=[i for i in range(5)if i!=h]
  X=[s for s in range(32)if (s>>h&1)==sg for _ in range(n[s]-c[s])];assert len(X)==6
  maximum=max(max(Counter(tuple(s>>i&1 for i in I)for s in X).values())for I in combinations(low,3))
  if maximum>2:reject.append((j,k));continue
  nc+=1
  deg=sorted(sum(sum(t*(1-2*((s>>u^s>>i)&1))for s,t in enumerate(c))!=0 for i in low if i!=u)for u in low);tri+=deg==[0,2,2,2]
 kept.append(nc)
assert reject==[(1,0),(1,3),(2,0)] and kept==[38,36,11] and tri==13
print('PASS: newly excluded',reject,'retained',kept,'including triangles',tri)
