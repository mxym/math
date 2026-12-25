"""Integer arithmetic for the physical singleton-field and its two lowest layers."""
from itertools import combinations,product
S=[frozenset(v)for v in combinations(range(5),4)]
assert min(len(a&b)for a,b in product(S,repeat=2))==3
for X in range(20,29):
 y=20-(40-X)
 assert y==X-20
 dxsq=21*10-7*(-2*y)
 assert dxsq-6*70+9*26==24+14*y
 assert 70-3*26==-8
assert {(a,b,c)for a,b,c in product(range(9),repeat=3)if a+b+c==8 and a+2*b+3*c==20}=={(a,4-2*a,4+a)for a in range(3)}
assert 24+23-2*7*2==38+23-2*7*3==19
assert 38+2*23+2*(2-7)-2*7*(2+2)==18<22
assert 38+3*23+2*3*2-2*7*6==35 and 35-33<3*2
assert 38+2*23-2*2-2*7*(2-(-2))==24
assert 5+1+2*6<40-21
print("PASS: singleton-edge identity; physical norms/angles; 024 receipt; X21 double-site square and all shift budgets.")
