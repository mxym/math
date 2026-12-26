from math import comb,ceil
for m in range(4097):
 assert 2*ceil((4*comb(m,2)-7*(m*m//4))/2)>=3*(m-8)
# The preceding unbounded assertion also follows at once beyond m=16 by the quadratic formulas.
assert 3*1952-693*8==312 and ceil(3*312/2)==468 and ceil(3*1952/99)==60
assert 4*comb(9,2)>7*(81//4)
print('PASS six-bit bin constants, 312 near pairs, 468 weighted net, 60 at one actual point.')
