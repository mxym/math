from fractions import Fraction as F
from math import ceil
assert __debug__
lo,hi=F(70,99),F(99,140)
assert lo**2<F(1,2)<hi**2
w=F(4831912064,314673649)+F(65149917308,944020947)
assert w==F(182255500,2160231)
n=F(16,17200)
A=F(1,86)+n*hi;C=F(1,4300)+n*hi;D=n*lo
assert A==F(3599,150500)-F(1,86)and C==F(169,150500)-F(1,4300)and D==F(14,21285)
A,C,D=[u*w for u in (A,C,D)]
assert(A,C,D)==(F(2239139,2160231),F(162274,2160231),F(11867800,213862869))
b=F(843941271446,71287623);assert A>C>0
assert ceil((b+281*D)/A)==11437 and ceil((b+281*D)/C)==157806
assert (4*4-1)%7==1 and min((24+20)/4,(24+28)/4,(20+28)/4)>10
print('PASS two defect rows, signed angle-8 gain, exact global weights, and 11437/157806 real-box bounds.')
