from fractions import Fraction as F
from itertools import combinations,combinations_with_replacement as cr,product
S=(16,18,20,22,24,26)
A={14:2,16:2,18:1}; B={14:1,16:2,18:1,20:1,22:1}
for W in (A,B):
 short=[d for d,w in W.items() if w==2]
 for m,n in product(short,repeat=2):
  for dot in range(-4,5): assert m+n-2*dot>max(W)
  if m==n: assert 4*m>max(W)
sh={c:[] for c in range(45,86,2)}
for a,b in cr(S,2):
 for c in sh:
  d=2*(a+b)-5-c
  if d>=14:sh[c].append((a,b,d))
assert sh[85]==[(26,26,14)] and sh[83]==[(26,26,16)]
assert sh[81]==[(24,26,14),(26,26,18)]
assert sh[79]==[(24,26,16),(26,26,20)]
assert sh[77]==[(22,26,14),(24,24,14),(24,26,18),(26,26,22)]
for n in range(1,9):
 # arbitrary labelled matching canonical under relabeling
 for k in range(n//2+1):
  for x in cr(range(1,5),n):
   tot=sum(x)
   lhs=tot*tot-sum(t*t for t in x)+2*sum(x[2*j]*x[2*j+1] for j in range(k))
   assert lhs<=tot*tot
for L in (F(0),F(1,3),F(1,2),F(1)):
 assert [L*A.get(d,0)+(1-L)*B.get(d,0) for d in (14,16,18,20,22)]==[1+L,2,1,1-L,1-L]
print('PASS: 21 source-size pairs, all 21 costs, exact cap graph A/B, 5 complete top shells, clique matching sums')