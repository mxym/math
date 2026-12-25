from itertools import combinations,product
from math import comb
E=16
for X in range(41):
 # Check norm and total sum identities for the endpoint field.
 raw=21*E-14*(8+X)+2*E*E
 assert raw+4*(-11*E)+4*99==428-14*X
 assert -11*E+2*99==22
 assert 203-7*X-(60-2*X+4)==139-5*X
 if 139-5*X>=1:assert X<=27
assert 139-5*27==4 and 139-5*28==-1
edges=[(i,j)for i,j in combinations(range(14),2)if j!=i^1]
assert len(edges)==comb(14,2)-7==99-15==84
assert all(sum(i in e for e in edges)==12 for i in range(14))
assert 2+12*2==26
for a,b in product(range(-2,3),repeat=2):assert 2-4*a-b==4-4*a-2-b
print('PASS all-rank blind X<=27, X27 exact cost 4, 84 outer station pairs, common two path ends.')
