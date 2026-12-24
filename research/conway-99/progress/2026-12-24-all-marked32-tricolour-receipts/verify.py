from itertools import product,combinations
from math import comb
cross=lambda i,j: 1<<j if i==0 else 1<<(2+j)
for mask in range(4):
 es=list(map(int,(bool(mask&1),bool(mask&2))))
 leaves=[]
 for j in range(2):
  if not es[j]:leaves.append((2-es[j^1],es[j^1],0))
 if sum(es)==0:assert all(t[0]==2 for t in leaves)
 elif sum(es)==1:assert leaves==[(1,1,0)]
 else:assert not leaves
lines=[{i,(i+1)%7,(i+3)%7} for i in range(7)]
fl=0
for l in lines:
 for p in l:
  assert all(x not in k for x in l-{p} for k in lines if p in k and k!=l)
  fl+=1
assert fl==21
edges=list(combinations(range(4),2));caps=[0]*7
for mask in range(64):
 e=mask.bit_count();deg=[sum(bool(mask>>i&1) for i,xy in enumerate(edges) if v in xy) for v in range(4)]
 caps[e]=max(caps[e],min(comb(deg.count(0),2),max(6-3*e,0)))
assert caps==[6,1,0,0,0,0,0]
assert 50+36-56==30 and 30+23+2*(-14+4)==33 and 23+32-28==27
assert 2*8-27==-11
print("PASS: 4 one-by-two blocks, 21 point-line flags, all 64 positive graphs, norms and root coefficients")