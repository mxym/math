"""Exact weighted 86-line comparison and the universal tangent slack on the no-016/026/337 face."""
from fractions import Fraction as F
A=F(392,97);c=F(59,16)
p=F(2239139,2160231);q=F(162274,2160231)
rhs=F(843941271446,71287623)
u=F(437,396);mu=F(182255500,2160231)
eps=F(11867800,213862869)
assert p>q>0
assert 20*p+29*q <=p*A*2*(2+c)
for d,maxo in [(4,95),(6,220),(8,375),(10,495),(12,740),(14,900),(16,1205)]:
 assert maxo<=A*d*(d+c)
assert (c-F(7,2))*18>=F(49,16)
demand=rhs+u*36*mu/14+281*eps
sup=25*p*A*9*(9+c)
assert sup<demand
print('PASS: weighted m=9 ceiling',sup,'strictly below demand',demand, '; unconditional G018 >= 7244 on this face.')
