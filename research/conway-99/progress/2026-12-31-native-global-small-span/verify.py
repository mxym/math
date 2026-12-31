from fractions import Fraction as F
from math import ceil,comb
assert [ceil(8*(3-F(17,8))-3-F(3*h,2)) for h in range(2)] == [4,3]
assert 3*8-2*comb(3,2)==18>17
for n in (18,20):
 assert 18-F(n,2)>0
for n,k,d in ((26,18,5),(34,19,9)):
 ball=sum(comb(n,i)for i in range((d-1)//2+1))
 assert ball>2**(n-k)
 print('PASS',n,'radius',(d-1)//2,'ball',ball,'available',2**(n-k))
print('PASS 17 rank and both binary/real dichotomy dimensions')
