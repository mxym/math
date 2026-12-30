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
X=set(range(5));two=list(map(set,combinations(X,2)));four=list(map(set,combinations(X,4)))
assert len(two)==10 and len(four)==5
assert {dot(a,a)for a in two}=={20}
assert {dot(a,b)for a,b in combinations(two,2)}=={6,-8}
assert {dot(a,a)for a in four}=={24}
assert {dot(a,b)for a,b in combinations(four,2)}=={10}
assert all(comb(n,2)<=2*n for n in range(6))
print('PASS: 2 axes determine the box; 024 split pairs',pairs,'; rank5/three box factors; native fiber <=5; 10 distinct 020 and 5 additional 024')

