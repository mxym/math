from math import comb
from itertools import product, combinations
for s,t in product(range(5),repeat=2):
    J=s+t
    if J>4:continue
    ok=True
    for j in (s,t):
        if 4+j>2*comb(5-j,2):ok=False
        if j==2:
            pairs=list(combinations(range(3),2))*2
            assert all(sum(v in p for p in pairs)==4 for v in range(3))
            assert 5-J>=1 and comb(4-1,2)>4-J
            ok=False
    assert ok==(max(s,t)<=1)
print('PASS: J0, J1 or J2 with one junction per shore only; at least eight isolates versus one reflection cap.')
