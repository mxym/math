from itertools import product,combinations
from collections import Counter
def graphs():
 yield []
 for lengths in ((4,), (8,), (3,5), (4,4)):
  edges=[];a=0
  for k in lengths:edges+=[(a+j,a+(j+1)%k)for j in range(k)];a+=k
  yield edges
 for mat in (((2,3),(4,5),(6,7),(8,9)),((2,3),(4,6),(5,7),(8,9)),((2,6),(3,7),(4,8),(5,9))):
  yield [*( (0,j) for j in range(2,6)), *((1,j)for j in range(6,10)),*mat]
def excess(x):return max(x,0)+abs(x)*(abs(x)-1)//2
total=0;end=[];before=[]
for E in graphs():
 e=len(E);N=[set()for _ in range(10)]
 for i,j in E:N[i].add(j);N[j].add(i)
 ct=ct0=0
 for rr in product((-1,1),repeat=10):
  total+=1;t=rr.count(1);s=2*t-10;P={i for i,v in enumerate(rr)if v==1};M=set(range(10))-P
  a=sum(rr[i]!=rr[j]for i,j in E);z=4*t-10+e//2-a
  assert z%2==0;k=z//2
  assert 4*(57+t+2*t*t-14*k)==78+4*t+210+2*s*s-14*e+28*a-2*(16*t-10)
  if t!=4 or k!=4:continue
  V=[(rr[i]-3*rr[i]+sum(rr[j]for j in N[i]))//2 for i in range(10)]
  if sum(map(excess,V))>2:continue
  ct0+=1;Q={i for i,x in enumerate(V) if x>0}
  assert len(Q)==2 and all(abs(x)<=1 for x in V) and Q<=M
  if e==4:assert not any(N[q] for q in Q) and all(not N[p]for p in P)
  elif e==8:
   assert all(not N[i]for i in (set(range(10))-set().union(*N))) and len([p for p in P if not N[p]])==2
   assert sum(rr[i]==rr[j]==1 for i,j in E)==1
  else:
   assert e==12 and Q=={0,1};assert {i for i in range(2,10)if V[i]==-1}==P
   assert all(len(N[i]&P)==2 for i in Q)
  u,v=Q
  if u in N[v]or any(V[j]!=-1 for j in N[u]&N[v]):continue
  if any(i in N[j] for q in Q for i,j in combinations([s for s in N[q] if V[s]==0],2)):continue
  if e==8:assert sorted(len(N[i])for i in range(10))==[0]*2+[2]*8
  if e==12:assert all((a<6)!=(b<6)for a,b in E if a>=2 and b>=2 and a not in P)
  ct+=1
 before.append(ct0);end.append(ct)
assert end==[0,15,8,0,0,0,1,6],end
assert [max(k for k in range(10)if 57+t+2*t*t-14*k>=11*(7-t))for t in range(2,6)]==[0,2,4,6]
assert 112-14*6==28 and 28+23-2*(14+4)==15 and 28+23+2*(-14+4)==31
print('PASS',total,'signed cores; t4,k4 positive-budget then L local flags',before,'->',end,'; maximum k at t2..5: 0 2 4 5 in L')
