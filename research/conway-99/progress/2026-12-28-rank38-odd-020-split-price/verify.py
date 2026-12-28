from itertools import product
from math import gcd
from functools import reduce
V=list(product(range(7),repeat=5));quad=lambda x:sum(a*a for a in x)%7
Z=[x for x in V if quad(x)==0];S=[x for x in V if quad(x)==1];p=(1,0,0,0,0)
def chi(k):return 0 if not k else 1 if k in (1,2,4) else -1
def accum(w):
 plus=minus=0
 for i,z in enumerate(Z):
  a=chi(sum(l*k for l,k in zip(w,z))%7)
  if a==1:plus|=1<<i
  elif a==-1:minus|=1<<i
 return plus,minus
X,Y=accum(p);D={}
for y in S:
 n=sum(l*k for l,k in zip(p,y))%7
 rel='+' if y==p else '-' if y==(6,0,0,0,0) else n
 a,b=accum(y);K=(X&a).bit_count()+(Y&b).bit_count()-(X&b).bit_count()-(Y&a).bit_count()
 assert rel not in D or D[rel]==K;D[rel]=K
print('isotropic',len(Z),'norm-one',len(S),'kernel',D)
co=[13*D['+']]+[2*m*j*D[r]for j,m,r in [(5,1,2),(3,2,4),(2,1,5),(1,1,6),(1,1,'-'),(0,1,0)]]
div=reduce(gcd,co);assert [x//div for x in co]==[312,20,0,-8,1,-48,0]
assert len(Z)==2401
print('PASS raw weights',co,'primitive',[x//div for x in co])
