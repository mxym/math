#!/usr/bin/env python3
"""Check integer reduction and range coverage for the conditional N123 high case."""
from collections import Counter
assert __debug__

# type, r, inclusive actual s_min, s_max, tested padded s, target (zero for raw)
T=[
 ("raw",0,0,7,7,0),("small",0,8,9,9,39),("small",0,10,12,12,41),("small",0,13,13,13,44),
 ("raw",1,1,5,5,0),("small",1,6,7,7,38),("small",1,8,9,9,40),("small",1,10,11,11,42),("small",1,12,12,12,44),
 ("raw",2,2,5,5,0),("small",2,6,6,6,39),("small",2,7,8,8,40),("small",2,9,10,10,42),("small",2,11,11,11,44),
 ("small",3,3,5,5,37),("small",3,6,7,7,40),("small",3,8,9,9,42),("small",3,10,10,10,44),
 ("small",4,4,5,5,39),("small",4,6,6,6,41),("small",4,7,8,8,42),("small",4,9,9,9,44),
 ("small",5,5,5,5,41),("small",5,6,6,6,42),("negative",5,7,7,7,43),("negative",5,8,8,8,44),
 ("negative",6,6,6,6,43),("negative",6,7,7,7,44),
]
scope={(r,s) for r in range(7) for s in range(r,14-r)}
seen=Counter()
for typ,r,a,b,s,T0 in T:
    assert r<=a<=b<=s and r+s<=13
    for sreal in range(a,b+1):
        seen[r,sreal]+=1
        # h+c+aH+bH=183, h=56-r, c=56-sreal; aH and bH <=42.
        assert 183-(56-r)-(56-sreal)==71+r+sreal
        foot=71+r+sreal-40
        assert foot==31+r+sreal and foot<=44
        assert foot-(20+r+sreal)==11
        # At least s-sreal fresh positions outside R union S remain.
        assert 36-r-sreal>=s-sreal
        if typ=="raw": assert T0==0
        elif typ=="small": assert T0==31+r+a<=foot
        else: assert a==b==s and T0==foot
assert set(seen)==scope and len(scope)==56 and set(seen.values())=={1}
assert Counter(x[0] for x in T)=={"raw":3,"small":21,"negative":4}
assert sum(x[0]!="negative" for x in T)==24
print("N123 high exact coverage:",len(scope),"actual pairs; 24 P2-free small/raw jobs + 4 unchanged negative-first jobs")
