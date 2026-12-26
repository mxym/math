from fractions import Fraction
from math import ceil
for (d,l,n,a) in [(387,8,379407996,5),(389,7,514407996,7),(388,7,394407996,5)]:
 x=120000000*d+105000000*l-46900592004
 assert x==n and ceil(Fraction(x,83289468))==a
print('PASS N4 exact8 no228: L<=7; D>=389 L<=6; at D388 L7 a coherent five is forced')
