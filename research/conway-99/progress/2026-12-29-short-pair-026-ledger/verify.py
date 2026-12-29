"""Arithmetic and actual 221 axis-index census; no scan of raw 026 fields."""
from itertools import combinations_with_replacement as cwr
from itertools import product
short=(14,16,18)
mat=tuple((s,t,(s+t-26)//2) for s,t in cwr(short,2))
assert mat==((14,14,1),(14,16,2),(14,18,3),(16,16,3),(16,18,4),(18,18,5))
for s in short:
 for j in range(s//2-3,s//2+1):
  t=12+s-2*j
  if t==12:continue
  assert t in short and (min(t,s),max(t,s),abs(11-j+s-18)) in mat
pure=[(r,i) for r in cwr((16,*range(20,42,2)),3) if sum(r)==72 and r!=(16,16,40)
 for i in range(1+r.count(28)) if 26 in r]
mixed=[(s,t,d) for d in (16,20,22,24,26,28,30,32,34,36,38,40)
 for s,t in cwr((14,*range(18,40,2)),2) if s+t+d==68 and (s!=t or s!=18) and (d<32 or s==14) and 26 in (s,t,d)]
assert pure==[((16,26,30),0),((20,26,26),0),((22,24,26),0)]
assert mixed==[(26,26,16),(22,26,20),(20,26,22),(18,26,24),(14,28,26),(18,24,26),(20,22,26),(14,26,28)]
print('PASS six short-pair entries, three positive-station cutoffs, three pure and eight mixed physical box coordinates')
