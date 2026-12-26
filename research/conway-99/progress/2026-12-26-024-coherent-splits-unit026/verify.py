from math import comb
from itertools import combinations,product
# Literal coordinate check of the unit upgrade, even for coherent fives spread over many residue lines.
for q in (-1,0,1):
 vals=(-1,1) if q else (-2,0,2) # 2*w
 cases=0
 for a in product(vals,repeat=5):
  if any(abs(sum(a[i] for i in I))>2 for I in combinations(range(5),2)):continue
  if any(abs(sum(a[i] for i in I))>2 for I in combinations(range(5),4)):continue
  b,c=q+sum(a),q-sum(a)
  assert b in (-2,0,2) and c in (-2,0,2);cases+=1
 assert cases
for k in range(2,7):assert 12*k-4*comb(k,2)=={2:20,3:24,4:24,5:20,6:12}[k]
for m in range(6):
 t=comb(m,2);assert t<=2*m and t<=m+2*comb(m,4) and 2*t<=3*m+5*(m==5)
 for I in combinations(range(m),4):
  assert tuple(j for j in range(m) if sum(12 if j==k else -2 for k in I)==6)==I
assert (24//4+20,24//4-20)==(26,-14)
print("PASS: unit 026 for every allowed coordinate; exact norms and all bin-4 inverses/prices.")
