#!/usr/bin/env python3
import json
from itertools import chain
from pathlib import Path
def price(root):
 files=['joinraw-edges.txt','edge39.txt','prop39.txt'];E0,E1,E2=[{tuple(map(int,r.split()))for r in Path(p).read_text().splitlines()}for p in files]
 V1,V2,V3=[set(map(int,Path(n).read_text().split()))for n in ['live142.dat','live59.dat','live9.dat']];W0={189,192,193}
 E=sorted((i,e,j,h)for i,e,j,h in E0 if (i,e)<=(j,h) and (i not in V1 or j not in V1 or(i,e,j,h)in E1) and (i not in V2 or j not in V2 or(i,e,j,h)in E2))
 p=json.loads((root/'port-price.json').read_text());den=p['den'];Y=p['price'];U=Y[-1];n=332
 assert len(Y)==3*n+2 and den==108 and Y[0]==6 and U<=0 and len(E)==13268
 # Boundaries have objective 1, internal port-flow and population variables have 0.
 yt=lambda i,e:Y[1+3*i+e]
 vals=[]
 for i in range(n):
  vals.append(-Y[0]-sum(yt(i,e)for e in range(3)))
  for e in range(3):vals.append(den+yt(i,e)+U*int(i in W0 and e!=0))
 for i,e,j,h in E:
  a=(1 if i in W0 and j in W0 and e==h==0 else -int(i in W0 and e!=0 and j not in V3)-int(j in W0 and h!=0 and i not in V3))
  vals.append(yt(i,e)+yt(j,h)-U*a)
 assert min(vals)>=0
 print('port price',len(E),'internal edges and',len(vals),'columns; nonzero potentials',sum(x!=0 for x in Y),'boundary / regular population >= 6/108; minimum coefficient',min(vals),flush=True)
