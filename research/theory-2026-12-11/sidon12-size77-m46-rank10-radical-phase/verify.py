from fractions import Fraction as F
from itertools import product
from math import comb,ceil
assert __debug__
z=-16;sigma=-1
assert z**4-((112+48*sigma)*z*z-1152-1152*sigma)==49152
assert 49152==4096*24//2
assert (45+63*13)//28==30
def sizes(b,c):
 v=(90+b+c,90-b-c,64+b-c,64-b+c)
 assert all(x%4==0 for x in v)
 a=tuple(x//4 for x in v)
 assert sum(a)==77
 return a
v=[]
for b,c in product((-7,1,9),repeat=2):
 a,d,e,f=sizes(b,c); k=a*d+e*f
 assert 8*k==6098-b*b-c*c
 val=1056-k+d
 assert 8*val==2530+b*b-2*b+c*c-2*c
 v.append(val)
assert max(v)==332
print("NONZERO_RADICAL_RESTRICTION",max(v),[ceil(2*(x-F(332,8))) for x in (79,84)],60)
v=[]
for b,c in product((-11,-3,5,13),repeat=2):
 a=sizes(b,c);k=sum(comb(x,2) for x in a)
 assert 8*k==5790+b*b+c*c
 val=1056-k+a[0]
 assert 8*val==2838-b*b+2*b-c*c+2*c
 v.append(val)
assert max(v)==351
for s,f0 in product((1,-1),(0,1)):
 hi=(108*s+4*(351-(2+f0)*int(s==1)))*F(1,32)
 lo=ceil(2*((84 if not f0 else 79)-hi))
 assert lo>{0:60,1:60}[f0]
 print("TRIVIAL_RADICAL_RESTRICTION",s,f0,hi,lo,60)
print("M46_AMBIENT_RANK10_EXACT_ARITHMETIC_OK")
