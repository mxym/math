from functools import lru_cache
from itertools import combinations_with_replacement, product
@lru_cache(None)
def eb(x,y,t):
 if x>y:return eb(y,x,t)
 bt=0
 def search(i,low,degs,pairs,rr):
  nonlocal bt
  if i==x:bt=max(bt,rr);return
  for m in range(low,1<<y):
   if m.bit_count()>min(t,4) or any((s&m).bit_count()>2 for s in pairs):continue
   d=[d+((m>>j)&1) for j,d in enumerate(degs)]
   if max(d,default=0)>min(t,4):continue
   if any(sum((n>>j)&(n>>k)&1 for n in pairs+[m])>2 for j in range(y) for k in range(j)): continue
   search(i+1,m,d,pairs+[m],rr+m.bit_count())
 search(0,0,[0]*y,[],0);return bt
js=[0,1,2,3,4,5,6,7,8,10]
ks=[8,7,6,7,8,7,6,7,8,10]
T={};S={}
for j,km in zip(js,ks):
 for a,b,c,d in product(range(6),repeat=4):
  k=a+b+c+d
  if a+b-c-d!=j or k>km:continue
  if any(20*t-2*t*t>36+sg*2*j for sizes,sg in [([a,b],1),([c,d],-1)] for s in sizes for t in range(s+1)):continue
  if j>=6 and c+d:continue
  if j==10 and (a!=5 or b!=5):continue
  if j==8 and sorted((a,b)) not in [[3,5],[4,4]]:continue
  val=0;pos=0
  for s,t,x in [(a,b,j),(c,d,-j)]:
   m=max(k for k in range(5)if 2*x>=-30+15*k-k*k);val+=eb(s,t,m)
   if x==j:pos=max(pos,eb(s,t,m))
  T[j,k]=max(T.get((j,k),0),val);S[j,k]=max(S.get((j,k),0),j*pos)
assert [max(v for (i,k),v in T.items() if i==j)for j in js]==[8,6,5,6,8,7,7,9,12,16]

assert [max(v for (i,k),v in S.items() if i==j)for j in js]==[0,4,8,15,28,35,42,63,96,160]
assert max(v for (i,k),v in S.items() if i==1 and k<7)==2
assert max(v for (i,k),v in S.items() if i==3 and k<7)==12
print('PASS full independent-shore pair table; 10 angles and both cost-seven exceptions.')
