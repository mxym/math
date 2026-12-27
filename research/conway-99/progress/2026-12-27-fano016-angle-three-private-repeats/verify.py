"""Zhang, Yongxian: integer consistency checks for the local blind-site proof."""
from itertools import product

for a in (2, 3, 4):
    i, j = a // 2, (a+1) // 2
    kept = set()
    for zp, zn in product(range(9-i), range(9-j)):
        if zp-zn != 3*(i-j): continue
        ep, en = 8-i-zp, 8-j-zn
        if (zp and en<4) or (zn and ep<4): continue
        if (zp>=2 and en<6) or (zn>=2 and ep<6): continue
        kept.add((zp,zn))
    assert kept == ({(0,3)} if a==3 else {(0,0),(1,1)})
    if a==3:
        zp, zn = next(iter(kept))
        k = 2  # the common f-positive of the two occupied Fano negatives
        assert (8-i-zp-(4*j-k),8-j-zn-(4*i-k)) == (1,1)
    c = 2*(16+30-2*a)-14-5
    print(a, sorted(kept), c)
print("blind-site sign counts, angle-three shore edges, three bank costs: PASS")
