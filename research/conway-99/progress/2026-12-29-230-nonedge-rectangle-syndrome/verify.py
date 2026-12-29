from itertools import product, combinations
from math import comb
h=range(15)
assert 22*14==77*4 and 22*21*2+22*14==77*4**2
for s in (2,4):
 for u in range(1<<comb(s,2)):
  counts=[2+((u>>i)&1) for i in range(comb(s,2))]
  assert 15*s-2*sum(counts)>=24
for b in range(3): assert 2*(2+b+4*(2-b))<24
for m in range(5): assert (m%2)>=m-2*comb(m,2)
for r,t in ((18,12),(17,13),(16,14)):
 assert 120-2*(r+t)+50-2*44==22
 assert 120-2*(r+t)+36-2*44<22
 assert all((s==v==7 and r==16) for s in range(7,20) for v in range(7,20) if s+v<=30-r)
n=0
for y,z,w,v in product((-1,0,1),repeat=4):
 if y-z!=w-v:continue
 d=y-z;e=y-w;L=y+v
 assert z+w==L and sorted([y,z,w,v])==sorted((L+i*d+j*e)//2 for i,j in product((-1,1),repeat=2))
 assert abs(d)+abs(e)<=2
 if L<=0:
  assert sum(a==1 for a in (y,z,w,v))==2*(int(abs(d)==2)+int(abs(e)==2))+(abs(d)==abs(e)==1)
 if L==-1:assert abs(d)+abs(e)==1
 if L==-2:assert not(d or e)
 n+=1
print('PASS: 22-coclique second moment; 66 closed-neighborhood ledgers; 3 root budgets; 3 saturated rows;',n,'rectangle site patterns')
