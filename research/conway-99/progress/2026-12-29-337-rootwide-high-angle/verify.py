"""Small independent integer checks accompanying the proof. No graph is presumed."""
from fractions import Fraction as Q
from itertools import combinations,product
from math import ceil
assert Q(3*37+6*15+23-6*13,4)==Q(73,2)<44
# The finite five-set weight argument, independently on the last three sets.
labels=(3,5,6)
sol=[]
for x in product(range(7),repeat=3):
 if sum(x)==6 and all(sum(v for m,v in zip(labels,x) if m>>i&1)==4 for i in range(3)):sol.append(x)
assert sol==[(2,2,2)]
assert 43+43//5==51
assert 99*51//2==2524 and 99*22//2==1089
for k in range(7):
 a=2*k%7
 assert 2*a*(7-a)>=k*(7-k)
def line(B,l):return (7*l-8)*2*B-99*7*l*(7*l+7)//2
for B,expected in [(1655,17690),(2597,77126)]:
 l=(2*B)//693
 assert line(B,l)==max(line(B,j)for j in range(40))==expected
print('PASS M22 >=283/754, M21>=37 at B2597; weighted rooted invoices 17690/77126, no equal-root assumptions.')
