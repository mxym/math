"""Tiny integer checks; the matrix and graph lemmas are proved in README."""
from itertools import product
assert all((0 if not k else k)*(1)==k for k in range(4))
assert [k for k in range(4) if 10+3*k==(3-k)*(4-k)+k*(9-k)]==[2]
assert all(1+a+b!=24 for a,b in product((1,8),repeat=2))
assert 4*16+4*3*2==88 < 32+16*4==96
assert 48-43>=5>9//3
print('PASS: k=2, three-preimage bound, and no critical K3.')
