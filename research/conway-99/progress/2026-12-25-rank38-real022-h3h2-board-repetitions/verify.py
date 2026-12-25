#!/usr/bin/env python3
"""Fixed finite graph certificate; no solver, floating point, network or dependencies."""
from itertools import combinations,combinations_with_replacement,product
from collections import Counter
from math import comb
from pathlib import Path
import json
I=range(8); A=(12,4,11,5); DECK={0:50,1:11,2:10,4:10,8:11,3:1,6:1,10:1}
def profile(cls,m,a,b):
 d=[(m>>i)&1 for i in range(4)]
 eta=d[0]+d[1]
 dc=(10 if cls<=1 else (6 if cls==7 else 2)+eta)-a-b
 d.extend([2*a+4*(cls==4),2*b+4*(cls==5),dc-d[2]-d[3]])
 return d+[14-sum(d)]
def col(c,m,d):
 return ([int(c==i) for i in I]+[int(c>=4 and m==u) for u in DECK]+
         [int(c==i)*d[j]-int(c==j)*d[i] for i,j in combinations(I,2)]+
         [d[i]*(d[j]-int(i==j))+int(c==i)*d[j] for i,j in combinations_with_replacement(I,2)])
def physical_columns(s):
 n=[1]*4+[22,2*s,22-s,51-s]
 for c,m in product(range(4,8),DECK):
  if m&3==3 and c!=6 or m&12 and c in (5,6):continue
  for a,b in product(range(1 if c==4 else 5),range(4 if c==5 else 2*s//5+1)):
   d=profile(c,m,a,b)
   if all(0<=d[i]<=n[i]-(i==c) for i in I):yield col(c,m,d)
def total(s,ap,aq,cp,cq):
 n=[1]*4+[22,2*s,22-s,51-s]
 t=n+list(DECK.values())+[0]*28+[2*n[i]*(n[j]-(i==j)) for i,j in combinations_with_replacement(I,2)]
 for i,(a,b) in enumerate([(ap,cp),(aq,cq),(3,0),(2,0)]):
  cc=col(i,A[i],profile(i,A[i],a,b));t=[z-h for z,h in zip(t,cc)]
 return t
def dot(a,b):
 assert len(a)==len(b)
 return sum(i*j for i,j in zip(a,b))
def run():
 rs=json.loads(Path(__file__).with_name('integer_rays.json').read_text())
 a8=[(1,1,1,2),(1,1,2,1),(1,1,2,2),(1,1,3,1),(1,1,3,2),(1,2,1,1),(1,2,1,2),(1,2,2,1),(1,2,2,2),(1,2,3,1),(1,2,3,2),(1,3,1,1),(1,3,2,1),(1,3,3,1),(2,2,1,1),(2,2,1,2),(2,2,2,1),(2,2,2,2),(2,3,2,1)]
 count=0;live=[];gap=None;cols=0
 for s in (7,8,10,11,14):
  rays=rs[str(s)]; cs=list(physical_columns(s));cols+=len(cs)
  assert all(all(isinstance(j,int) for j in v) and min(dot(v,c) for c in cs)>=0 for v in rays)
  for ap,aq,cp,cq in product((1,2),(1,2,3),range(4),range(4)):
   if ap+aq>5 or ap+cp>4 or aq+cq>4 or max(cp,cq)>2*s//5 or 11+s>17+ap+aq+cp+cq:continue
   count+=1;y=total(s,ap,aq,cp,cq);val=min(dot(y,r) for r in rays)
   if val>=0:live.append((s,ap,aq,cp,cq))
   elif gap is None or -val<gap:gap=-val
 assert count==224 and live==[(8,*v) for v in a8] and len(live)==19
 assert sum(map(len,rs.values()))==20
 # The per-board bound uses only height sums and pair codegrees.
 caps=[]
 for h in range(12):
  ztot=11-h;dp={0:0}
  for _ in range(h):
   nex={}
   for z in range(min(ztot,8)+1):
    k=8-z
    g=(k-2)*min(k,7-k) if 3<=k<=7 else 0
    for used,score in dp.items():
     new=used+comb(z,2)
     if new<=2*comb(ztot,2):nex[new]=max(nex.get(new,-1),score+g)
   dp=nex
  caps.append(max(dp.values()))
 assert caps==[0,6,12,18,24,30,36,32,24,8,0,0]
 print('PASS: %s coarse charts, 20 integer separating rows, %s physical columns, 205 excluded, 19 narrow 016 survivors, minimum strict margin %s. Mother caps %s.'%(count,cols,gap,caps))
if __name__=='__main__':run()
