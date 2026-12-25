"""Enumerate every axis-edge and diagonal-pair stratum; price every integer site column."""
from pathlib import Path
import json
from model import model
p=json.loads((Path(__file__).parent/'prices.json').read_text());used=set();left=[];k=0;n=0
for m in (8,9):
 for t in range(m//2+1):
  for e in range(29):
   d=model(m,t,e)
   if d is None:continue
   name=f'{m}:{t}:{e}';ks,C,b=d
   if name not in p:left.append(name);continue
   y=p[name];used.add(name)
   assert len(b)==len(y) and all(type(u)is int for u in y) and y[-1]>=0
   def dot(c):return sum(v*w for v,w in zip(c,y))
   assert dot(b)<0, name
   assert all(dot(c)>=0 for c in C), name
   k+=1;n+=len(C)
assert set(p)==used and left==['8:0:12','8:0:13','8:1:13']
print('PASS:',k,'exact strata,',n,'priced integer site types; survivors only',left)
