"""Exact endpoint projection, no-018 finite extensions and hereditary angle budgets."""
from fractions import Fraction as Q
from itertools import product
from math import comb
from collections import Counter
from functools import lru_cache
def tau(n,k):
 a,b=divmod(n,k);return k*a*(a-1)//2+b*a
square={x*x%7 for x in range(7)}
def ext(k):
 C=Counter()
 for v in product((4,1,-1,2,-2),repeat=k):
  r=((sum(x*x for x in v)-pow(k-1,-1,7)*sum(v)**2)*pow(4,-1,7))%7
  if (k==6 and r)or(k==5 and r not in square):continue
  C[v.count(4),sum(abs(x)==1 for x in v),sum(abs(x)==2 for x in v),r]+=1
 return C
six=ext(6);five=ext(5)
assert min(a+2*b for (i,a,b,r)in six)==3
assert {(i,a,b,r):k for(i,a,b,r),k in five.items()if a+2*b==1}=={(4,1,0,0):5}
deficit=[Q(2,7)*(16-sum(x)/Q(2))for x in ((3,6,6,10),(5,4,4,5),(2,0,0,2),(9,7,7,9))]
assert deficit==[1,2,4,0]
def rho(s):return (44+39*s)/(9+4*s)
def e(n,s):return 3*n+2*(4-s)*n*n/(9+4*s)
b5=[];b6=[]
for n in range(55):
 b5.append(min(tau(n,4),b5[n-5]+2*(n-5)-min(5,n-5))if n>=5 else tau(n,4))
 b6.append(min(b5[n],b6[n-6]+3*(n-6))if n>=6 else b5[n])
assert all(b6[n]>=tau(n,6)for n in range(55)) and all(b6[n]==tau(n,4)for n in range(16,55))
mx=[];m20=[]
for j in range(17):
 s=Q(j,2)
 assert rho(s)==Q(44,9)+Q(35,9)**2*s/(7+Q(28,9)*s)
 for n in range(3,55):
  assert e(n,s)==Q(2,7)*(Q(21,2)*n+(8-rho(s))*n*n)
 mx.append(max(n for n in range(3,55)if b6[n]<=e(n,s)))
 m20.append(max(n for n in range(3,55)if comb(n,2)<=e(n,s)))
assert mx==[54]*7+[42,28,21,17,15,14,13,12,11,11]
assert m20==[54,54,54,21,13,10,8,7,7,6,6,5,5,5,5,5,5]
print('PASS 4 endpoint types; 15625/3125 finite six/five traces, weighted cross cost 3; cost-one five-root exceptions 5; 55 cardinality tariffs; all J thresholds:',mx,m20)
