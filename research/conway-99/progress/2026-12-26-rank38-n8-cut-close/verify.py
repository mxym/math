from fractions import Fraction as F
from math import ceil
m=28;n=99
cut=14*23-2*(6*6+(6*6-2*17)//2)
assert cut==248
cutxor=2*ceil(F(11*m*(n-m),2*n));assert cutxor==222
cutunion=(cut*2+cutxor)//2
G=ceil(F(144310,69)+70*8);assert G==2652
coverage=(G//2-693)+cutunion-693
assert coverage==299
print("PASS: 248, 222, 359 boundary edges, 633 double edges, 299 distinct unusable companions")
for d in (412,413,414):
 old=F(2073587-(d-414)*1804,91)
 surplus=448*d+F(60,43)*d*d+32*(old-coverage)-F((16*d)**2,38)
 assert surplus<0
 print("PASS: D",d,"upper minus lower",surplus)
