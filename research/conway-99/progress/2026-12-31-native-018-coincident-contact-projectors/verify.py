from fractions import Fraction as F
from itertools import product
assert 36-2*10==16 and 36-2*8==20
assert 20+23-28<21
cases={10:(F(5,9),F(4,9),F(1,3)),8:(F(4,9),F(5,9),F(1,9)),7:(F(7,18),F(11,18),0)}
n=0
for u,(beta,c,dq)in cases.items():
 assert beta==F(u,18) and c==1-beta and dq==2*beta-F(7,9)
 for ps,po,qs,miss,empty in product(range(9),range(3),range(6),range(2),range(2)):
  # selected nonempty groups with sizes distributed as evenly as possible; one extra unselected group
  for t in range(min(4,ps)+1):
   if bool(t)!=bool(ps):continue
   counts=[ps//t+(i<ps%t)for i in range(t)] if t else []
   s=t+empty;P=ps+po;G=P+2*qs+miss
   group=sum(F(v+beta*v*(v-1),v)for v in counts)
   assert group==beta*ps+c*t
   assert beta*G+c*s-dq*qs-(group+F(7,9)*qs)==beta*(po+miss)+c*empty
   n+=1
print('PASS common normalized projection budget; u=10,8,7; three exact Q coefficients; finite ledger checks',n)
