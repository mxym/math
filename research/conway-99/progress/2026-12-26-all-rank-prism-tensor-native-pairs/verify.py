from fractions import Fraction as F
from math import comb
import itertools
assert 99*7//3==231 and 230-18==212 and 36*6==216
for t in range(13):
 a=[32-t,144+3*t,36-3*t,t]
 assert min(a)>=0 and sum(a)==212 and sum(j*x for j,x in enumerate(a))==216 and sum(comb(j,2)*x for j,x in enumerate(a))==36
 assert 4**3+sum((1-j)**3*x for j,x in enumerate(a))==60-6*t
 assert 64+18*16+sum((-2)**j*x for j,x in enumerate(a))==240-27*t
for z,on in [(F(4,3),1),(-F(2,3),0),(F(1,3),0)]:
 assert z*z==-z/3+F(2,9)+2*on
for diag,edge in ((0,0),(0,1),(1,0)):
 w=3*diag-edge+F(1,9)
 h=21*w+F(231,9)
 assert h==63*diag-21*edge+28
 assert (h+5)%3==0 and h/3+F(14,9)+F(1,9)==(h+5)/3
assert [n for n in range(11,53)if n%2==1 and (9*n-11)%7==0]==[23,37,51]
for p in (0,1000,1103,1104):
 k=(343*(13860-12*p)+99**2*F(11,9)-23*99**2)/28
 assert k==162162-147*p
assert 162162//147==1103 and 162162%147==21 and comb(99,2)-21==4830
print('PASS: native cubic pair fields, exact all-pair budget 162162−147P, P≤1103.')
