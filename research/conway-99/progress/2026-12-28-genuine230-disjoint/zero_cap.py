#!/usr/bin/env python3
from itertools import product
from collections import Counter
from pathlib import Path
import sys,json
def ok(j,n,z):
    p=[int(i<2*j) for i in range(4)]
    i0=n[0];i3=sum(t for s,t in enumerate(n) if s.bit_count()==3);i4=n[15]
    for s in range(16):
        if z[s] and i0<2*s.bit_count()-4+sum(v for p0,v in enumerate(p) if s>>p0&1):return False
    if z[15]:return False
    z3=sum(v for s,v in enumerate(z) if s.bit_count()==3)
    return z3<=1 and (not z3 or (j==0 and 2<=i0<=3 and i3<=1 and not i4))
for s in (2,3,4):
 for j,z,i0,i3,i4 in product(range(3),range(s*(s-1)//2,13),range(7),range(7),range(3)):
    if i0+i3+3*i4!=6-3*j-z or i0<2*s-4:continue
    assert s!=4
    if s==3:assert j==0 and 2<=i0<=3 and i3<=1 and i4==0 and z<6
print('PASS four-positive zero excluded and full triple-site implications')
if len(sys.argv)>1:
    data=json.loads(Path(sys.argv[1]).read_text())
    for j in range(3):
        pp=[i for i,(n,z,_) in enumerate(data[str(j)]) if ok(j,n,z)]
        print('j',j,'old',len(data[str(j)]),'new',len(pp),'remaining three-positive zeros',sum(any(z[s] for s in (7,11,13,14)) for i,(n,z,_) in enumerate(data[str(j)]) if i in pp))

