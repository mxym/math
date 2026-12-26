# Independent integer identities for the two new reflected receipts.
from itertools import product
assert 3*23+6*(-5)==39 and 39+23-2*(9+9+2)==22
assert 2*23+2*(-5)==36 and 36+23-2*18==23
for t in (2,-2,4,-4):
 assert len({t%7,(-t)%7,(4*t)%7,(-4*t)%7})==4
for k in (0,1):
 n=74+36-2*(16-7*k)
 assert n==78+14*k and (n-46)//2==16+7*k
assert 2*(14-2)==24!=14
print('PASS cap sign, reflection square, all four disjoint residue multipliers, cap collision square and odd supports')
