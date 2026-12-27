from collections import Counter
from itertools import combinations, product
from math import comb

R=(53,77,83,106,154,166,169,212)
C=tuple(sum(((r>>j)&1)<<i for i,r in enumerate(R)) for j in range(8))
singles=0
for side,opposite in ((R,C),(C,R)):
    for i,j in combinations(range(8),2):
        common=side[i]&side[j]
        assert common.bit_count() in (1,2)
        if common.bit_count()!=1: continue
        cap=common.bit_length()-1
        blind=255^(side[i]|side[j])
        assert blind.bit_count()==1; z=blind.bit_length()-1
        centers=opposite[cap]&opposite[z]
        assert centers.bit_count()==2 and not centers&(1<<i|1<<j)
        singles+=1
assert singles==16
xcount=Counter()
for p in range(8):
    for q in range(8):
        if not R[p]>>q&1:continue
        squares=sum((R[p]&R[j]).bit_count()-1 for j in range(8) if j!=p and R[j]>>q&1)
        xcount[squares]+=1
assert xcount=={2:16,3:16}
# Enumerate unordered degrees of occupied square labels on an edge.
# The constraints below deliberately include only consequences valid for every diagram.
upper={}
profiles=0
for a in range(13):
 for b in range(13-a):
  for c in range(13-a-b):
   for d in range(13-a-b-c):
    for e in range(13-a-b-c-d):
     n=(a,b,c,d,e); m=sum(n); S=sum(i*k for i,k in enumerate((0,)+n))
     for x in range(13-m):
      if (S+x)%3:continue
      r=(S+x)//3
      if x>r or 3*r-2*x>comb(m,2):continue
      # A label on s lines needs at least s distinct other labels.
      if any(s>=m and k for s,k in enumerate((0,)+n)):continue
      # And every through-line of the size-3 kind needs one further distinct label.
      if sum(k*min(s,m-1-s) for s,k in enumerate((0,)+n))<3*(r-x):continue
      # Independent capacity: all other lines sharing a label with a given line
      # are distinct. Deficits of underfilled labels are paid per incidence.
      if sum(k*s*(5-s) for s,k in enumerate((0,)+n)) < max(0,13-r)*(r-x)+max(0,9-r)*x:continue
      assert 7*r+12*x<=140
      profiles+=1
      upper[r]=max(upper.get(r,-1),x)
assert tuple(upper.get(r,-1) for r in range(21))==(0,1,2,3,4,5,6,7,7,6,5,4,4,3,3,2,1,1,1,0,0)
assert 140*693//(7*32+12*16)==233
print("PASS: 16 C8 single diagonals; edge distribution",dict(xcount),";",profiles,"edge profiles; 416D<=97020, D<=233")