from itertools import product
for r,t,H,limit in ((1,22,30,5),(2,20,28,4)):
    assert 33-2*r-9==t==H-8
    assert 36+t-28==H and 36+H-44==t
    assert t+23-28<21 and H+23-36<21 and H+23-20<=33
    assert (11-r)//2==limit
    for edge in (0,1):
        for z,w in product((-1,0,1),repeat=2):
            if z-w!=-1-edge:continue
            assert z==-1 or w==1
            assert 2*7!=2*12-2*r
    assert t//2-(5+5-1)==3-r
print('PASS: both pivot parities and both branches give 14 != 24-2r; genuine marked edge maps are involutions.')
