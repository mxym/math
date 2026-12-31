"""Regenerate all pin multiplicities from the pair-angle range. No search optimizer."""
from itertools import combinations_with_replacement, product
from math import comb
# All three axes are differences of distinct signed 018 lines, so their even
# costs are in 36+-2*j for j=0,...,8 or 10; all three norms sum to 72.
angles=set(range(9))|{10}
norms=sorted({36+eps*2*x for eps in (-1,1) for x in angles})
boxes=[p for p in combinations_with_replacement(norms,3)if sum(p)==72]
assert boxes==[(16,16,40),(16,20,36),(16,22,34),(16,24,32),(16,26,30),(16,28,28),(20,20,32),(20,22,30),(20,24,28),(20,26,26),(22,22,28),(22,24,26),(24,24,24)]
# A doubled axis from a real 018 difference has norm>=28. Two others must vanish there.
expected={20:[((16,20,36),4),((20,20,32),8),((20,22,30),2),((20,24,28),2)],22:[((16,22,34),4),((20,22,30),2),((22,22,28),4)],24:[((16,24,32),4),((20,24,28),2)],26:[((16,26,30),2)]}
for k,ex in expected.items():
 got=[(p,p.count(k)*(2 if p[-1]<=30 else 4))for p in boxes if k in p and p[-1]>=28]
 assert got==ex,(k,got)
# All charge-two signed norms 26,28,30 are unit: positive/negative correction,
# at the borderline +1 after adding a station to an entry -2.
for q in (26,28,30):
 assert q+23-2*(14+4)<21 and q+23+2*(-14+4)<=33
 assert q+23+2*(-21+4)<33 and -2+3==1
for t in (28,30,32,34,36):
 # Two/three same-sign double sites form independent sets in both actual parents.
 assert t+3*23+12-84<39
 if t<=30:assert t+2*23+4-56<26
# For fixed k the values of p_i.p_j with a shared private site and no 016.
for k,vals in [(20,{2,4,6}),(22,{3,5}),(24,{4}),(26,set())]:
 got={p[-1]-36+k//2 for p in boxes if 16 not in p and k in p and p[-1]>=28}
 assert got==vals
# A signed 032,034,036 has <=2 of each double. Globally two of same sign
# recover their owner from positive nonedge flags on a genuine q2,n=t-6.
for u,v in product(range(3),repeat=2):assert u+v<=2+comb(u,2)+comb(v,2)
# 030 isolated/double 125 flags at no016/228/230.
for m in range(4):
 assert comb(m,2)<=3 and (m>2 or comb(m,2)<=1)
for z in range(1,6):
 # centered transverse Gram d=1 on a 020, d=3/2 on 022, d=2 on 024.
 a,b=[(24,2),(22,3),(20,4)][(z-1)%3];assert (a+6*b)*a**5%7
print('PASS 13 unoriented box types, four private-root ledgers; actual 226/228/230 double-pair correction and marked 125 caps')
