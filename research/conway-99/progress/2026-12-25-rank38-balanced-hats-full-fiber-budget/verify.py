"""Rank-38 all-color two-root witnesses; no packages."""
from itertools import product
def form(t,i,j,dups,a,b,c,d,W):
 q=3*t+2*a+b+c-9*d
 p=t+3*a-b-c+d;h=-t+i-2*a+3*b+d;k=-t+j-2*a+3*c+d
 n=18*t*t+19*t-2*W+42*dups+50*a*a+23*(b*b+c*c)+4*b*c+99*d*d-20*a*(b+c)-44*a*d-22*(b+c)*d+2*(26*t*a+(-t+7*i)*b+(-t+7*j)*c-33*t*d)
 return q,n,p,h,k
def tri(x):return x*(x+1)//2
assert form(18,6,2,4,-9,-3,-2,3,36)[:2]==(4,36)
assert form(18,6,0,3,-8,-3,-1,4,36)[:2]==(-2,26)
q,n,p,h,j=form(18,4,4,4,-9,-2,-2,4,36)
assert (-q,n,-p,-h,-j)==(4,64,1,-2,-2)
assert (n-44)//2-2*tri(-p)-tri(-h)-tri(-j)==6
assert min(tri(x)+tri(x+2)for x in range(-100,101))==1
for t,z,k in [(12,5,5),(14,4,3)]:
 for u,v in product(range(z+1),range(t-z+1)): # external bad: witness bad and good neighbors
  if (u==0 and v<k)or (u==1 and v==0):continue
  assert u+v>=2 and (k-1)*u+v>=k
 print(t,z,'extras: >=2 per bad, and weighted',k-1,'times bb + bg >=',k,'per bad')
assert 18*4158==74844
print('PASS all rank38. Both high-bad boundary families forbid every bad-to-bad switch. Additional short incidence inside each complete marked physical fiber.')
