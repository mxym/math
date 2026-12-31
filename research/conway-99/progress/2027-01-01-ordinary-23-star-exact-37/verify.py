from pathlib import Path
from math import comb
from collections import Counter
import json,runpy
p=Path(__file__).resolve().parent
def chk(model,w,z,B,ordered):
 cols,ids,rhs,ine=model;order=sorted(ids,key=repr);v=[0]*len(rhs)
 for i,a in w:
  assert 0<=i<len(order) and type(a) is int and a;i=ids[order[i]] if ordered else i;assert not v[i];v[i]=a
 assert all(v[i]<=0 for i in ine)
 err=max([0]+[sum(a*v[i]for i,a in col)-1000000*cost for col,cost in cols])
 L=sum(a*b for a,b in zip(rhs,v))-B*err;assert -( -L//1000000)==z
 return len(cols)
G=runpy.run_path(str(p/'coarse.py'));seen=set();H=set();terms=0
for ns,z,w in json.loads((p/'coarse.json').read_text()):
 h=ns[1];assert ns==[12-h,h] and 0<=h<=12 and h not in seen;seen.add(h);terms+=len(w)
 chk(G['population'](12,5,23,36,(7,),ns),w,z,12+66,False)
 if z<=253:H.add(h)
assert seen=={h for h in range(13)if 2*(12-h)+7*h<=72<=6*(12-h)+11*h} and H=={4,5,6,7}
mods=[runpy.run_path(str(p/(n+'.py')))for n in ('triples','fours','lenses')]
frames=mods[0]['group_frames'](12,5);need={f for f in frames if f[0]in H};done=set();cnt=Counter();cols=0;zs=[]
for f in sorted(p.glob('rows-*.json')):
 for fr,s,z,w in json.loads(f.read_text()):
  fr=tuple(fr);assert fr in need and fr not in done and 0<=s<3 and z>253;done.add(fr);cnt[s]+=1;terms+=len(w)
  cols+=chk(mods[s]['population'](12,5,23,36,7,fr),w,z,12+66+23+comb(12,3)+(comb(12,4) if s else 0),True);zs.append(z)
assert done==need and len(need)==32
print('PASS 12/5/23 s36 impossible: 4 high sizes,',len(done),'mate orbits;',dict(sorted(cnt.items())),'model counts;',cols,'fine columns;',terms,'integer entries; smallest certificate',min(zs),'>253.')
