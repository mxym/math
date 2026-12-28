"""Exact full palette-free j=6,7 extension of the published through-field role catalogue."""
from pathlib import Path
from collections import Counter
import runpy,json,sys
H=Path(__file__).resolve().parent
P=Path(sys.argv[1]).resolve()if len(sys.argv)>1 else H.parent/'2026-12-28-121-through-016-angle-cap'
g=runpy.run_path(str(P/'verify.py'));assert sorted(g['orbs'].values())==[8]*4
P0=json.loads((H/'prices.json').read_bytes());st={}
for j in (6,7):
 sums=[];tags=set();cols=0;gaps=[]
 for p,q in g['orbs']:
  d=g['boards'](p,q,(j,));sums.append((sum(d.values()),len(d)))
  for b in d:
   key=str(j)+'_'+''.join(map(str,b));assert key not in tags;tags.add(key);stored=P0.pop(key)
   br,gap,nc,ys=stored;assert tuple(br)==b and type(gap)is int and gap>0
   rhs,cc=g['model'](b);assert len(cc)==nc and len({i for i,y in ys})==len(ys);assert all(type(i)is type(y)is int and 0<=i<len(rhs)for i,y in ys)
   assert -sum(rhs[i]*y for i,y in ys)==gap
   assert all(sum(c[i]*y for i,y in ys)>=0 for c in cc)
   gaps.append(gap);cols+=nc
 assert sums==({6:[(24,12),(24,12),(8,4),(8,4)],7:[(9,6),(9,6),(1,1),(1,1)]}[j])
 st[j]=(sums,len(tags),cols,min(gaps));print('j =',j,st[j])
assert not P0;print('PASS all high-angle through cases; no rank or palette assumption.')
