from fractions import Fraction as F
assert 224**2>F(1624,9)*272
assert 189**2>112*318
assert F(189**2,322)+F(7,18)*81/9>112
assert (35*9-2*36-18*13)==9
for l in (8,9):
 d=389; a=120000000*d+105000000*l-46900592004; b=83289468
 assert -((-a)//b)==l
print('PASS signed/unsigned projection, common 8 and common 9; D389 endpoints')
