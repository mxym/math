from itertools import product,combinations
from collections import defaultdict
tab=defaultdict(list)
ij=list(combinations(range(4),2))
for p,*S in product(range(2),*([range(4)]*4)):
 I=p+sum(S)
 for hh,delta in [(0,-4),(2,3),(4,10)]:
  o=I-delta
  if not 0<=o<=24 or o+I>22:continue
  for lo in range(5):
   a=[1]*lo+[8]*(4-lo);core=[I-S[j]for j in range(4)]
   if any(x>y for x,y in zip(core,a)):continue
   for q in product(range(2),repeat=6):
    if any(not 3<=I-S[j]-S[k]+v<=4 for v,(j,k) in zip(q,ij)if a[j]==a[k]==8):continue
    x=[a[j]-core[j]-sum(v for v,kl in zip(q,ij)if j in kl)for j in range(4)]
    if not all(0<=v<=9 for v in x):continue
    x0=22-I-o-sum(q)-sum(x)
    if not 0<=x0<=20:continue
    tab[hh,lo].append((I,o,p,sum(q),sum(x),x0))
for (hh,lo),v in tab.items():print(hh,lo,len(v),'I',min(r[0]for r in v),max(r[0]for r in v),'o',min(r[1]for r in v),max(r[1]for r in v),'pIs',sorted(set((r[2],r[0]) for r in v)),flush=True)
assert {(h,l):sorted({r[0] for r in vs}) for (h,l),vs in tab.items()} == {(0,1):[3],(0,2):[2],(0,3):[0,1],(0,4):[0,1],(2,0):list(range(4,9)),(2,1):[3,4]}
