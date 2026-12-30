"""Arithmetic attached to the proof; the cited rank and angle facts are inputs."""
from math import comb
from itertools import combinations
# Entries are integral; excluded 5 denotes the rank-38 genuine-026 payment.
A={0,1,2,3,4,6,7,8};angs=A|{-i for i in A}
pairs=sorted((i,12-i)for i in angs if i<=12-i and 12-i in angs)
assert pairs==[(4,8),(6,6)] and 24%7 and 12%7
assert 2*20>72-2*20 and 2*14==28
for m in range(1001):
 q,r=divmod(m,5);t=5*comb(q,2)+r*q
 assert m*m<=5*(m+2*t) and m<=5+t
 assert t==max(k*m-5*comb(k+1,2)for k in range(q+2))
assert len({k%7 for k in (-2,0,2)})==3 and 12%7==(-2)%7
def dot(a,b):return 14*len(a&b)-2*len(a)*len(b)
Z=set(range(6));assert dot(Z,Z)==12
assert all(2*comb(n,2)<=3*n for n in range(5))
print('PASS: two-axis recovery; 024 cross pairs',pairs,'; rank5, box factors and coherent fiber refund')
