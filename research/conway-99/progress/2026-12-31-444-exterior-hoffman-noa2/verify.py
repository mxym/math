from itertools import product,combinations
from fractions import Fraction as F
from math import floor
assert [(t,3*t-26) for t in range(23)if 0<=3*t-26<=4]==[(9,1),(10,4)]
assert {tuple(sorted(z))for z in product(range(13),repeat=3)if all(9<=a+b<=10 for a,b in combinations(z,2))}=={(4,5,5),(5,5,5)}
def sides(i,s):return ((0,s,s),(s,0,-s),(s,s,0))[i]
def agree(i,s,j,t):k=3-i-j;return sides(i,s)[k]==sides(j,t)[k]
assert not any(all(agree(i,x[i],j,x[j])for i,j in combinations(range(3),2))for x in product([-1,1],repeat=3))
# Each small side has at most one active from independence with its facing five-set.
# Verify allocations without assuming which side or active belongs to a chosen block.
small=[(a,b,c,d)for a,b,c,d in product(range(2),repeat=4)if a+b+c+d==4]
assert small==[(1,1,1,1)]
assert (5+2)-4==3>1 and 22-5-5-4-2==6
def bound(d,j):
 a=F(j,24)**2;return floor(d*(d+2)*(1-a)/(3-(d+2)*a))
assert [bound(d,j)for j in (11,10)for d in(8,7)]==[70,44,52,36]
print('PASS Hoffman 9/10, independent 555/554 sign obstruction, 3>1 far contacts; 70/44 and 52/36')
