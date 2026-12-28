from itertools import product
from math import comb
def bin2(n): return n*(n-1)//2
for h,m in product(range(15),repeat=2):
    u=max(0,h-1)
    assert bin2(h)+bin2(m)-u*m==(u-m)*(u-m+1)//2>=0
for deg in range(11): assert bin2(4+deg)==6+4*deg+bin2(deg)
def residual(s,t,b,w):return s*(s-7)+t*(t+13-2*s)-3*b-w
def cycle(s,k):return residual(s,k,k,k)
for s in range(7,22):
    assert cycle(s,4)==s*s-15*s+52
for s in [7,8,9]: assert cycle(s,4)<0
for s,e in [(10,1),(11,1),(12,2),(13,3),(14,5)]:assert cycle(s,4)<9*e
assert [cycle(9,i) for i in [3,4,5,6]]==[0,-2,-2,0]
assert all(cycle(8,k)<0 for k in [3,4,5])
assert residual(7,2,1,0)<0
assert cycle(10,5)==cycle(10,6)==0
print('PASS: all 225 local integer prices, both shores, square e thresholds, 018 cycles, 016 triangles/squares/pentagons, Fano edge, 020 cycles')
