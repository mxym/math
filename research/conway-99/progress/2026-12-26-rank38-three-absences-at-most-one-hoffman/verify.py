#!/usr/bin/env python3
from itertools import combinations
def envelope(hist,cap,g):
    left=g;p=0
    for k,n in sorted(hist.items()):
        z=min(left,n*cap);p+=z*k;left-=z
    assert left==0
    return p
def pos(x):return max(0,x)
single={0:385,1:308}
sp={0:7,1:168,2:504,4:14}
assert sum(sp.values())==693 and sum(k*n for k,n in sp.items())==4*22*14
for g in range(2773):
 assert envelope(single,4,g)==pos(g-1540)
 assert envelope(sp,4,g)==pos(g-28)+pos(g-700)+2*pos(g-2716)
 for s in [1,8]:
  hist={0:165+10*s,1:440-20*s,2:88+10*s}
  assert sum(hist.values())==693
  assert envelope(hist,4,g)==pos(g-4*(165+10*s))+pos(g-4*(605-10*s))
assert max(4*(165+10*s) for s in (1,8))<1088
print("PASS: 11092 exact edge-fill envelopes; g>=1088 and B=0 force J<=1 at rank 38.")

