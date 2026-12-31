from itertools import product
from math import comb
assert __debug__
assert 3*88==264 and 3*(6*4+76)+2*3*72==732
assert 732-5*264+6*99==6
H=list(range(7));bs=[(h-2)*(h-3)for h in H]
assert bs==[6,2,0,0,2,6,12]
pop=[]
for n0,n1,n4,n5 in product(range(2),range(4),range(4),range(2)):
 if 6*(n0+n5)+2*(n1+n4)!=6:continue
 if 2*n4+4*n5>=3*(20-3*6):pop.append((n0,n1,n4,n5))
assert pop==[(0,0,3,0)]
assert [(a,b,c) for a,b,c in product(range(4),repeat=3) if a+b==a+c==b+c==2]==[(1,1,1)]
assert not any(a!=b and a!=c and b!=c for a,b,c in product(range(2), repeat=3))
print('PASS: h moments 264/732, sole excess profile 3 doubly full at h=4, each pair shares one, 8 invalid colorings.')
