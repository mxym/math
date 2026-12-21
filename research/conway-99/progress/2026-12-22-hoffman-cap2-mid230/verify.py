from itertools import product
Y2=3*22+2*3*8
assert Y2+39-2*3*19==39
assert 44+2+39-2*2*19==9
for k in range(3):
 z=14-2*k; singles=18-3*k
 assert k+z*2-singles==10
 assert (18-k)+singles+4*k==36
assert [36+2*k*k-7*k for k in range(5)]==[36,31,30,33,40]
print('raw339 triple inversion; directed raw036 overlaps, costs and signs: PASS')
