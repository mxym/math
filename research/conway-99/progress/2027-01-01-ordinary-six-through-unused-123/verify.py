from itertools import product
# Scalar products: [d_a^2,d_b^2,d_a.d_b]=[23,23,-5].
def chargecost(p,q,k,w):
 return 23*(p*p+q*q)-10*p*q+16*k+2*w-14*(p-q)*k
for w in range(-60,140):
 assert chargecost(2,-1,6,w)==2*w-21
 assert chargecost(1,-1,6,w)==2*w-16
 assert chargecost(2,-2,7,w)==2*w-56
 assert chargecost(2,-2,8,w)==2*w-96
# Test the scaled private-bank solution on each kind of row,
# and actual nonsingularity for every possible private cycle size.
from fractions import Fraction as Q
def det(A):
 A=[list(map(Q,row))for row in A];d=1
 for i in range(len(A)):
  j=next((j for j in range(i,len(A))if A[j][i]),None)
  if j is None:return 0
  if i!=j:A[i],A[j]=A[j],A[i];d=-d
  q=A[i][i];d*=q
  for j in range(i+1,len(A)):
   t=A[j][i]/q
   if t:
    for v in range(i,len(A)):A[j][v]-=t*A[i][v]
 return d
for n in range(3,25):
 assert det([[4*(i==j)+int((i-j)%n in (1,n-1))for j in range(n)]for i in range(n)])>0
for k in range(19):
 c=Q(k,4)
 assert k+(-c)+c == -4*(-c) and -k+c+(-c) == -4*c
 if k%4==0 and 8<=k:assert 2*k+2*(3*k//4)==14*k//4
# Four-fold row sums and matching on the six edges of K4.
edges=[(i,j)for i in range(4)for j in range(i)]
cnt=0
for a in product((-2,0,1,2),repeat=6):
 dat=[[a[t]for t,e in enumerate(edges)if i in e]for i in range(4)]
 if not all(sum(x)==-2 and x.count(-2)<=1 for x in dat):continue
 assert a.count(-2)==2 and a.count(0)==4;cnt+=1
assert cnt==3
for k in (6,7):
 opts=[(i,12-i)for i in range(13)if i+2*(12-i)==3*k]
 assert opts==([(6,6)]if k==6 else [(3,9)])
for w in (21,22,23):
 assert 2*w-16-8-12 in (6,8,10)
print('Four-sum: exactly 3 perfect matchings, cross-terms all zero. Six/seven/eight cost identities and private counts PASS.')
