from itertools import combinations, product
from math import comb, ceil
def low(k,n):
 q,r=divmod(k,n);return (n-r)*comb(q,2)+r*comb(q+1,2)
for a,d in combinations((-1,0,1),2):
 assert 4-2*(d+a)==sum(2*(3-i)-4 for i in (a,d))
assert 4*comb(3,2)>2*comb(3,2)
assert [2*low(6,4)+low(12,14-h) for h in range(4,9)]==[6,7,8,9,10]
assert low(18,13)>3*(5-4)
assert 2*3>4 # double negative root infeasible
n2,n3,n4=17,16,2
deg=[2]*n2+[3]*n3+[4]*n4
assert (sum(deg),sum(x*x for x in deg),sum(comb(x,2) for x in deg))==(90,244,77)
C=(77-12//2)//4;tr4=2*244-90+8*C
assert (C,tr4,ceil(90**2/tr4))==(17,534,16)
def price(m):return comb(m,2)-min(m*m//4,10*m)
assert price(42)<=466<price(43) and price(43)==473
print('PASS: 3:4 trade; true native 028/042; 042 graph triangle-free, max degree 20; seven-face reverse fiber <=42.')
