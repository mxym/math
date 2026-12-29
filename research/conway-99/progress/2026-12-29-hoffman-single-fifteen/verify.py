from fractions import Fraction as F
from itertools import combinations_with_replacement
g=lambda z:(z+6)*(z-1)
occ=42*F(1,9)+21*F(4,9)
assert occ==14
budget=(g(14)*16-F(142,9)*16**2-5*occ)/2
assert budget==F(229,9)
trips=[a for a in combinations_with_replacement(range(-7,2),3) if sum(a)==0]
assert min(-sum(map(g,a)) for a in trips)==12
assert 13*12>budget+5*3*g(-7)
assert min(-g(z) for z in range(-5,1))==6
bad=int(budget/6)
assert bad==4 and 16-bad-1>9
print("PASS: deficit",budget,"external minimum 12, exceptions",bad,"native intersection-eight lower",414-1-22*15-1)
