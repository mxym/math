"""Verify the numerical bounds of the common-neighbor argument."""
from math import comb
if not __debug__:raise RuntimeError("use assertions")
p=comb(33,2)
assert p==528 and 3*33+627-2*8==710
for k in range(33):
    assert comb(k,2) >= 21*k-231
for h in range(4):
    thresholds=[]
    for z in range(7):
        n=710-4*h+10*z
        b=21*n-231*33-h*(21+comb(21,2))
        assert b==7287-315*h+210*z
        q=(b+p-h-1)//(p-h)
        assert q>=13
        if h<=1 or (h==2 and z>=1) or z>=3:assert q>=14
        thresholds.append(q)
    print('h',h,'lower bounds for z=0..6:',*thresholds)
assert 6342>528*12
print('PASS: at least thirteen pure common two-neighbors.')
