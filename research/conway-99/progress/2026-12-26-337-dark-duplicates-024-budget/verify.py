from math import comb
from fractions import Fraction as Q
B=lambda s:s*s-15*s+52
assert [B(s) for s in range(7,12)]==[-4,-4,-2,2,8]
assert all(max(x-2,0)<=Q(comb(x,2),3) for x in range(5))
assert 4*(11-3)*2==64>10*comb(4,2)
assert 2*51-40+4==66
cap=Q(120,1)/(52-36+Q(18*18,66))
assert int(cap)==5
assert [2*2*3,1+int(cap)]==[12,6]
print('PASS: blind square field ≥020; 64>60; size-13 rational cap',cap,'; actual physical 12/6 budgets')
