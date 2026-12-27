from itertools import product
live=[]
for u,m,r in product(range(36),range(3),(6,7)):
 n=u+m
 if n<35 or (n==35 and r==6):continue
 if m==2 and n<(37 if r==6 else 39):continue
 if (u,m,r) in [(34,1,7),(35,0,7)]:continue
 live.append((u,m,n,r))
assert set(live)=={(35,1,36,6),(35,1,36,7),(35,2,37,6)}
# The preceding assertion regenerates the original three-row ledger at 45754170.
# The complete double-copy proof is 984dd139, not the smaller earlier one-outer-common exclusion.
live=[row for row in live if row!=(35,2,37,6)]
assert live==[(35,1,36,6),(35,1,36,7)]
print('PASS E212 ledger: only the two single-copy rows (u,m,n,real rank)',live)
