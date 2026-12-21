#!/usr/bin/env python3
from pathlib import Path
from fractions import Fraction as F
import json,gzip
D=Path(__file__).parent
with gzip.open(D/"force127.json.gz","rt") as f:P=json.load(f)
V={k:list(map(F,r)) for k,r in P["native"].items()}
R={k:list(map(F,r)) for k,r in P["rows"].items()}
O=V["_o"]; assert O==[0]*137+[1]
def I(*l):return [sum(c*r[j] for c,r in l)for j in range(138)]
assert R['capN121-6802']==I((6802,O),(-344,V['U121']))
expected={
 "18,26,127":F(1203,7),
 "18,20,26,127":F(3208,9),
 "18,26,121,127":F(48817,7),
 "18,26,125,127":F(38285,27),
 "18,26,127,230":F(91752,101),
}
assert P['duals'].keys()==expected.keys()
for k,(b,c) in sorted(P['duals'].items()):
 b=F(b); assert b==expected[k] and b>0
 W=[(F(x),R[j]) for j,x in c.items()]
 assert all(x>0 and len(r)==138 for x,r in W)
 assert I((b,O),*W)==I(*[(344,V[f'U{int(i):03}']) for i in k.split(',')])
 print(k,b,len(W))
