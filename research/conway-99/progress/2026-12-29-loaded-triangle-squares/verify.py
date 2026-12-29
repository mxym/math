from itertools import product,combinations
from collections import Counter
hlo=1000;alo=1000;count=0
for b in range(694):
 for m in range(b+1):
  for t in range((98-2*b-8*m)//4+1):
   for B in range(98-2*b-8*m-4*t+1):
    S=322+2*(b+m)+t;T=98-2*b-8*m-4*t-B
    h=693-b-T; H=231-(693-h); A=(6*H-2*S+1)//2
    assert h==595+b+8*m+4*t+B and H==133+b+8*m+4*t+B and A==77+b+22*m+11*t+3*B
    assert 6*H<=4*S or A>S  # infeasible extremes need not be realized
    hlo=min(hlo,H);alo=min(alo,A);count+=1
c=Counter()
for bits in product((0,1),repeat=4):
 n=sum(bits);opp=bits[0]*bits[2]+bits[1]*bits[3];assert n<3 or opp
 assert n<=2+2*(n>=3);c[n]+=1
assert (count,hlo,alo)==(67925,133,77) and sorted(c.values())==[1,1,4,4,6]
print('PASS',count,'integer ledgers; H >=',hlo,'A >=',alo,'; 16 distinct side subsets')
