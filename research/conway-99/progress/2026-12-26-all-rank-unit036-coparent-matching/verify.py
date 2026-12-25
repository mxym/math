from fractions import Fraction as F
from math import comb
def square(n):return 2*n*n+14*n
def bal(S,n):
 a,b=divmod(S,n);return (n-b)*a*a+b*(a+1)**2
assert 16*2+32+4-32==36 and square(3)==60 and 4*36==144
assert max(n for n in range(100)if 100*n*n<=36*square(n))==18
assert bal(100,36)==284 and 284+58>square(10)
assert F(16*100+8*10*2+36*4,36*16-16)==F(17,5)
assert max(n for n in range(100)if 17*n*n<=5*square(n))==10
assert bal(79,32)==203 and 203+46>square(8)
print('PASS: matching and absolute 9/4 inverse; green 5/3 inverse; no presumed stock disjointness.')
