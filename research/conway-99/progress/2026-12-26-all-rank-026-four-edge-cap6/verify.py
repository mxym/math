from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import comb
cost=[]
for a in range(4):
 assert (3+a)+F((2-a)**2,2+a)>=F(13,3)
 choices=[v for v in combinations_with_replacement(range(-7,8,2),2+a) if sum(v)==(2-a)*7]
 cost.append((3+a)*49+2*(4-a)+min(sum(i*i for i in v) for v in choices))
print('7-split single-shore costs',cost)
assert min(cost)==221 and (442-(2*49+24*7)+15)//16==11
assert 13*2*4**2>3*(2*4**2+24*4)
assert comb(7,2)<6*comb(3,2)+comb(4,2)
print('PASS, n=7 forces ≥11 red edges, a seven-site C4-free graph has ≤10')
