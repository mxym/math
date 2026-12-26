from itertools import product
from collections import Counter
G=((36,0,0,0,0),(0,4,2,0,0),(0,2,4,0,0),(0,0,0,4,2),(0,0,0,2,4))
v=(4,-2,-2,-2,-2)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mv(a):return [dot(g,a)for g in G]
def audit(p):
 counter=Counter()
 for a in product(range(p),repeat=5):
  if not any(a):continue
  b=mv(a)
  if any(x%p for x in b)or dot(a,v)%p or dot(a,b)%(2*p*p):continue
  counter['isotropic']+=1;found=False
  for t in [0,3]:
   for c in product(range(-2,3),repeat=5):
    y=[b*p+r for b,r in zip(c,a)]
    num=dot(y,mv(y))+2*t*p*dot(y,v)+3*t*t*p*p
    assert num%(p*p)==0
    cost=2*t*t+7*(num//(p*p))
    if(t==0 and cost==14)or(t==3 and cost<33):
     assert t==0 or cost==25
     counter[t]+=1;found=True;break
   if found:break
  assert found
 return counter
assert audit(2)==Counter({'isotropic':15,0:9,3:6})
assert not audit(3)
def shells(t,n):
 # The W component inequality restricts the raw array's effective charge u=t+9z.
 ans=[]
 for u in range(-20,21):
  if (u-t)%9 or 28*u*u+11*t*t>9*n:continue
  z=(u-t)//9; tar=n+5*u*u+22*z*u-99*z*z
  if tar<0 or tar%14:continue
  pairs=[]
  for x,y in product(range(-10,11),repeat=2):
   R=(x,y,u-x-y);v=dot(R,R)
   if 14*v<=tar:pairs.append((R,v))
  for R,a in pairs:
   for C,b in pairs:
    if 14*(a+b)==tar:ans.append((R,C,z))
 return ans
assert len(shells(2,36))==9 and len(shells(3,39))==1 and len(shells(0,28))==12 and not shells(0,42)
print('PASS native rook saturation: 15 order-two cosets give 9 native 014 and 6 impossible (3,25); no order-three cosets. Negative-charge convention: nine 236, one 339, six unoriented 028, no 042 in the complement.')
