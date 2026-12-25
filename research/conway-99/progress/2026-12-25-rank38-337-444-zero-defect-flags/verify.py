from fractions import Fraction as Q
from math import comb
from itertools import product
# Physical decks: size, D1_P value, b entry. Positive pair is inside Q.
deck=[(2,3,1),(2,-2,-1),(16,-1,-1),(8,-1,0),(17,0,-1),(54,0,0)]
assert sum(n for n,_,_ in deck)==99
assert [sum(n*x for n,x,y in deck),sum(n*y for n,x,y in deck),sum(n*x*x for n,x,y in deck),sum(n*x*y for n,x,y in deck)]==[-22,-33,50,26]
# Enumerate all aggregate 44-set incidences satisfying the summed root equation D_P.Q=-2, a necessary condition; no field-existence assertion.
rows=flags=0
for h,p,z,r in product(range(3),range(17),range(9),range(18)):
 f=44-(2+h+p+z+r)
 if not 0<=f<=54: continue
 counts=(2,h,p,z,r,f)
 if sum(x*k for (n,x,y),k in zip(deck,counts))!=-2:continue
 rows+=1
 t=sum(y*k for (n,x,y),k in zip(deck,counts))
 def vecfun(g):
  return sum(k*g(x-1-y)+(n-k)*g(x-y) for (n,x,y),k in zip(deck,counts))
 assert vecfun(lambda c:c)==-33 and vecfun(lambda c:c*c)==83+2*t
 assert vecfun(lambda c:c==-2)==h+z and vecfun(lambda c:c==1)==19-r
 assert t+23==h+z+17-r
 if t==-23:
  flags+=1
  assert h==z==0 and r==17 and p==8 and f==17
  assert vecfun(lambda c:c==-1)==35 and 26-t-37==12
assert flags==1
assert Q(-23)+Q(44,3)==Q(-25,3) and (-25*pow(3,-1,7))%7==1
def J(n,k,d):
 a,t=divmod(k*d,n)
 return (n-t)*a*(d-a)+t*(a+1)*(d-a-1)
def F(d):return Q(2*J(8,4,d)+J(54,17,d),2)
caps=[44,12,6,4,4,3,3,2,2,2]
for R,K in zip(range(16,26),caps):
 assert F(K+1)<R*comb(K+1,2)
 assert F(K)>=R*comb(K,2)
assert [19*comb(d,2)-F(d) for d in [5,8,12,20]]==[3,38,132,486]
print('PASS: %d aggregate incidences, unique zero-defect deck, matching involution, 10 star separation caps and exact short prices.'%rows)
