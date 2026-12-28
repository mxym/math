from fractions import Fraction as F
from itertools import product
def ck(n,s,k):
 c=F(5,12)*n*n
 assert k*s-k*k/4+F(6,5)*(s-n/6)**2==k*n/6-F(11,24)*k*k+F(6,5)*(s-n/6+5*k/12)**2
 assert F(1,2)*(2*n/11*n/6-F(11,24)*(2*n/11)**2)==n*n/132
 assert n/12-F(11,48)*(2*n/11)==n/24 and 220*n*n/132==4*c and 216*c==90*n*n
for n in map(F,(1,7,275)):
 for s in map(F,(0,1,46)):
  for k in map(F,(0,1,3,19,F(7,3))):ck(n,s,k)
assert F(2,5)<F(5,12)-F(1,132)
count=0
for p in product(*[range(i+1,6) for i in range(5)]):
 # Optional omitted arrows from zero-weight groups can only remove nonnegative terms.
 c=[0]*6
 for i in reversed(range(5)):c[i]=1-c[p[i]]
 assert all(c[i]!=c[j] for i,j in enumerate(p))
 for h in product(range(3),repeat=5):
  v=h+(0,);k=sum(v)
  assert 4*sum(v[i]*v[j] for i,j in enumerate(p))<=k*k
  count+=1
print('PASS 120 forward forests,',count,'integer-weight samples, exact key coefficients. 110Q <= 45L^2+a8.')
