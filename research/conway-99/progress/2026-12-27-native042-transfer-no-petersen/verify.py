from itertools import product
from math import comb
sh=((4432,4420,12,96,72,0),(1963,1845,0,0,0,0),(3615,3524,23,184,88,0),(5041,4981,8,64,64,0))
assert tuple(map(sum,zip(*sh)))==(15051,14770,43,344,224,0)
for m1,m2,m3,eL in product(range(7),repeat=4):
 if 2*m1>2*eL:continue
 M=m1+m2+m3;inc=m1+2*m2+3*m3
 assert M<=inc and 2*M<=inc+eL
for n in range(2,30):
 assert (n*(3*n)>=2*(9*n+8*(3*n)//2))==(n>=14)
print('PASS old 4-shard totals, bad edge ends, girth-six cubic threshold 14')
