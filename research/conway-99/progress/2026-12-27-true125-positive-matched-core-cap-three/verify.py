from itertools import product
from math import comb
assert 2*comb(4,2)-2==10 and 4*14-2*10-4==32
assert comb(6,2)-3==12<15
for u in range(5):
 dot=14+u;d=50-2*dot;w=22+2*u
 assert d+w==44 and (d,w) in [(22,22),(20,24),(18,26),(16,28),(14,30)]
assert {(16+16-d)//2 for d in [16,22]}=={5,8}
# Extremal comparison, allowing all possible e, even values omitted by actual graph geometry.
assert not [(e,k)for e in range(46)for k in range(3)if 40+4*e-9*k<=4*min(6,5+e)]
assert [e for e in range(46)if 16+2*e<=3*min(6,5+e)]==[1]
assert 16+2==3*6 and 8*3==24
assert 10+4+8+9==31 and 10-4-8-9==-11
print('PASS physical 2K2 wing/scalar prices, no four and unique separated triple at e=1')
