from fractions import Fraction as F
from itertools import product
from math import ceil,comb
assert __debug__
assert all((w-1)*(w-5)>=0 for w in range(-15,14,4))
assert (45-1)*(45-5)==1760 and (-15-1)*(-15-5)==320
for f in (0,1):
 a6=(64*(50+2*27-6*f)-1760)//320
 a5=(32*(50+2*59-6*f)-1760)//320
 assert (a6,a5)==((15,11) if not f else (14,10))
 assert 2*(2*a6)<65
 print("EXTERIOR_PAIRING_CAP",f,a6,a5)
assert (45+15*13)//28==8
n=(29,16,16,16); k=sum(comb(x,2) for x in n)
assert sum(n)==77 and k==766 and 2*528-k+n[0]==319
for s,f in product((1,-1),(0,1)):
 x=F(108*s+4*(319-(2+f)*int(s==1)),32)
 lower=ceil(2*((79 if f else 84)-x))
 upper=(90 if not f else 84) if s==-1 else (74 if not f else 68)
 assert lower==({(1,0):82,(1,1):73,(-1,0):95,(-1,1):85}[s,f])
 assert lower>upper
 print("AMBIENT_BOUND",s,f,x,lower,upper)
print("M46_RANK10_ONLY_HYPERBOLIC_EXACT_OK")
