from itertools import combinations,product
from math import comb,ceil
from fractions import Fraction as F
from collections import Counter
def integers(n,tot):
 a,r=divmod(tot,n);return (n-r)*comb(a,2)+r*comb(a+1,2)
def span(B):
 X=[0]
 for b in B:X+= [x^b for x in X]
 return X
def sizes(B):return dict(sorted(Counter(x.bit_count()for x in span(B)).items()))
assert [[ceil(2**k*(3-F(n,8))-3-F(3*h,2))for h in range(4)]for n,k in ((18,3),(20,4),(22,5))]==[[3,2,0,-1],[5,4,2,1],[5,4,2,1]]
assert integers(18,32)>2*comb(4,2)and integers(20,48)>2*comb(6,2)
assert integers(22,48)==2*comb(6,2)and 48-2*22==4
# For five octads at length 20 or 22 with every pair meeting twice,
# enumerate the multiplicities of sites hit 0,...,5 times.
def hist(n,m=5):
 def go(i,a,b,c,P):
  if i>m:
   if a==b==c==0:yield P
   return
  for z in range(a+1):
   if z*i>b or z*comb(i,2)>c:break
   yield from go(i+1,a-z,b-i*z,c-z*comb(i,2),P+[z])
 return list(go(0,n,8*m,2*comb(m,2),[]))
for n in (20,22):
 A=hist(n);print('n',n,'five-cover site histograms',A)
 assert max(sum(a[1::2])for a in A)<=8
 assert [a for a in A if not sum(a[1::2])]==[[n-20,0,20,0,0,0]]
E=list(combinations(range(5),2))
V=[sum(3<<(2*j)for j,e in enumerate(E)if i in e)for i in range(5)]
H=span(V[:4]);assert len(set(H))==16 and V[4]==H[-1]and sizes(V[:4])=={0:1,8:5,12:10}
assert sorted(x for x in H if x.bit_count()==8)==sorted(V)
# Enumerate pair occupation numbers of one further generator: the four
# star conditions and ten star-pair conditions force one of each twin.
h=Counter()
for v in product(range(3),repeat=10):
 if sum(v)!=10:continue
 if any(sum(v[j]for j,e in enumerate(E)if i in e)!=4 for i in range(5)):continue
 if any(sum(v[j]for j in range(10)if (y>>(2*j))&1)!=6 for y in H if y.bit_count()==12):continue
 h[v]+=1
assert h=={(1,)*10:1}
b=(3<<20)|sum(1<<(2*j)for j in range(10))
assert sizes(V[:4]+[b])=={0:1,8:5,12:26}
A=[(3<<12)|(3<<14)|15,(3<<12)|(3<<16)|(15<<4),(3<<14)|(3<<16)|(15<<8)]
assert sizes(A)=={0:1,8:3,12:4}
# All possible nonzero six-word counts in the rank-fifteen length-18 case.
assert sizes([63,255<<6,3855<<6])=={0:1,6:1,8:3,14:3}
assert sizes([63,63<<6,(63<<12)|(7<<6)|7])=={0:1,6:2,12:5}
assert sizes([63,63<<6,63<<12])=={0:1,6:3,12:3,18:1}
print('PASS: all three tight no-four-overlap forms; length-18 six-word alternatives; no graph realization asserted.')
