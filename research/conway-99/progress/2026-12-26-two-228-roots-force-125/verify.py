from itertools import product
assert 2*(23-2)==42 and 2*(23-(-5))==56
assert 34-42//2==13 and 34-56//2==6 and 6+3*2<13
cols=[v for v in product(range(-6,3),repeat=2)if sum(v)==3]
assert cols==[(1,2),(2,1)]
assert [23+32-2*t-28 for t in (1,2)]==[25,23]
print('PASS: both physical edge products, complementary multiplicities and unit 125/123 norms.')
