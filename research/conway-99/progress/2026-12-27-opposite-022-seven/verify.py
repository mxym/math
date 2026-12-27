from itertools import product
from math import comb
c={0,1,-1,2,-2,4,-4}
assert {(i,j)for i in c for j in c if i+j==-3}=={(-4,1),(1,-4),(-2,-1),(-1,-2)}
assert 7*(3*4-4)==56>40
assert 7*(-1-1)+4==-10 < -8
assert 2*4==8 and comb(9,2)==4*9 and 4*8-comb(8,2)==4
assert max(sum(x)for x in product((0,1),repeat=9)if max(sum(x[i*3+k]*x[j*3+k]for k in range(3))for i in range(3)for j in range(i))<=2)==7
print('PASS four possible row sums, distinct-summand norm, matching capacity, all 512 residual triples; at most seven')
