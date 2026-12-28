"""Standard library cross-check of all finite local profile and triple counts."""
from itertools import combinations
from math import comb
H=(10,2,(4,0,0,4,4,0));L=(6,6,(8,0,0,4,0,0));J=(9,1,(4,0,0,6,2,0))
for t in range(5):
    assert 2*comb(t,2)-3*t+4-comb(t,3)==(4,1,0,0,0)[t]
    assert 2*comb(t,2)-3*t+4-comb(t,3)<=2*max(0,2-t)
cand=[]
for a in range(15):
 for b in range(15-a):
  for c in range(15-a-b):
   if not a+b+c:continue
   t=[v for n,v in zip((a,b,c),(H,L,J))for _ in range(n)]
   r=sum(v[0]for v in t);u=sum(v[1]for v in t)
   if r!=2*u or r%4 or r>96:continue
   if any(12-v[2][0]+v[1]>=len(t)for v in t):continue
   if sum(12-v[2][0]for v in t)+r>168:continue
   cand.append((a,b,c))
assert cand==[(6,6,0)],cand
for h in range(4):
 cap=sum(all(not {2*i,2*i+1}<=set(S)for i in range(h))for S in combinations(range(6),3))
 assert cap==20-4*h
 P=57-3*h
 assert 2*P-3*60+4*24==30-6*h>cap
print('PASS: all five 4-block intersections, sole candidate 6H+6L, all 4 matched-port cases strictly impossible.')
