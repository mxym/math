"""Integer audit of the residual shell and all positive-pair labels."""
from itertools import combinations,combinations_with_replacement
from collections import Counter
P=range(3)
pairs=list(combinations(P,2))
for k in range(4):
 assert 12-2*k>=6
 for d in range(4):
  if 4+k<=6-d:
   assert k<=2 and (k!=2 or d==0)
for e in range(7):
 c=42+4*23+4*6-14*e-2*4*14
 assert c==46-14*e and (c<44 if e else c<44+8)
st=Counter()
# All unselected negative sites touching P; k≤2. Each positive sends exactly
# two incidences, so at most six nonempty supports need be listed.
parts=[(i,)for i in P]+pairs
for n in range(3,7):
 for v in combinations_with_replacement(parts,n):
  if any(sum(i in w for w in v)!=2 for i in P):continue
  neg=sum(len(t)==2 for t in v)
  nz=6-neg
  if nz>3:continue
  assert neg==nz==3 and list(v)==pairs
  forced={tuple(sorted((j,k)))for j,k in combinations(range(3),2)if set(v[j])&set(v[k])}
  assert len(forced)==3
  for j,k in forced:
   cap=set(v[j])&set(v[k]);assert len(cap)==1
   other,=set(range(3))-{j,k}
   assert tuple(sorted((j,other))) in forced and tuple(sorted((k,other)))in forced
  st[tuple(v)]+=1
assert sum(st.values())==1
assert [4*((3-p)//2)for p in range(4)]==[4,4,0,0]
assert [2*((3-p)//2)for p in range(2)]==[2,2]
print('PASS: six-edge budget, complete remaining-positive signatures, one forced residual triangle, cost-42 debit, split caps 4/4/0/0 and 2/2.')
