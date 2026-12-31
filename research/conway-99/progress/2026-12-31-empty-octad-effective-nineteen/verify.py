from itertools import combinations
from math import comb,ceil
from fractions import Fraction as F
edges=list(combinations(range(8),2))
# Enumerate all possible nonzero incidences at b=16 without any label symmetries.
surv=[]
for h in range(3):
 a=6-2*h
 live=0
 for E in combinations(edges,a):
  D=[0]*8
  for x,y in E:D[x]+=1;D[y]+=1
  if any(D[x]+D[y]!=3-h for x,y in E):continue
  assert h==1 and sorted(D)==[1]*8
  marks=[v for v in range(256)if v.bit_count()==4 and all(((v>>i)^(v>>j))&1 for i,j in E)]
  assert len(marks)==16 and all(v^255 in marks for v in marks)
  assert any((v^w).bit_count()==2 and ((v|w)^255).bit_count()==3 for v,w in combinations(marks,2))
  live+=1
 surv.append(live)
assert surv==[0,105,0]
tails=[(b,k,b-2*k)for b in range(19,35,3) for k in range(b//2+1)
 if 8+k+max(ceil(F(2*(b-2*k),3)),ceil(F(16*(b-2*k),b-2*k+15)))<=18]
assert tails==[(19,9,1)]
assert not any(v.bit_count()==4 and all((v>>i&1)==(v&1)for i in range(8))for v in range(256))
assert sum(comb(28,i)for i in range(4))==3683>2**10
print('PASS b=16 named missing-pair graphs',surv,'all transverse/cube contradictions; effective residual tails',tails,'no uniform weight-four bit; Hamming 3683 > 1024')
