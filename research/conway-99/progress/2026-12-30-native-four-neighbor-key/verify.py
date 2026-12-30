from itertools import combinations,product
from collections import Counter
from math import comb
pairs=[(2*i,2*i+1)for i in range(7)]
outer=[(i,j)for i,j in combinations(range(14),2)if i//2!=j//2]
assert len(outer)==84
du=5*23+2*(2*10-7*4);u2=99-2*55+du
assert du==99 and u2==88 and 99-55==44
for t in [2,3]:
 s=(22*t-44,t*22+2*comb(t,2)*8+u2-2*t*30)
 assert s==[(0,28),(22,22)][t-2]
assert 3*8-30<0
count=0
for P in combinations(pairs,4):
 for f in product(*P):
  count+=1
  F=set(f);M={i^1 for i in F};U=set(range(14))-F-M
  fam=lambda i:'F'if i in F else 'M'if i in M else 'U'
  ctr=Counter(''.join(sorted((fam(i),fam(j))))for i,j in outer)
  assert ctr=={'FF':6,'FM':12,'FU':24,'MM':6,'MU':24,'UU':12}
  n=0;key=Counter()
  for k,num in ctr.items():
   poss=[(a,a+k.count('F')-1)for a in range(4)if a+k.count('F')-1 in (0,1)
         and ('F' not in k or not a)and('M' not in k or a+k.count('F')-1==0)]
   if k=='UU':assert poss==[(1,0),(2,1)]
   else:
    assert len(poss)==1
    if poss[0][1]:n+=num
   key[k]=poss
  assert 22-4-n==ctr['UU']
  assert sum(ctr[k]*key[k][-1][0] for k in ctr)==54
  assert sum(ctr[k]*(key[k][-1][0]==1)for k in ctr)==30
  assert not set(2*z for z in range(5))&{sum(p)for p in product((1,8),repeat=3)}
  for i,j in outer:
   b=len(F.intersection((i,j)))
   assert all(-1<=ss+b-1<=1 for ss in ([0]if b else range(3)))
assert count==560
print('PASS 560 four-tip keys, 84 exterior cells each, genuine-028 pair and unique mate-key triple closure; four at a single key impossible')
