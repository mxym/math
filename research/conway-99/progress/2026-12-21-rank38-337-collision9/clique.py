from itertools import product
from collections import Counter
def scan(dim,d,t):
 a=(1,0)+(0,)*(dim-2);b=((0,1)if t==0 else(2,2))+(0,)*(dim-2)
 def dot(v,y):return sum(x*z for x,z in zip(v[:-1],y[:-1]))+d*v[-1]*y[-1]
 def ok(v,y):return dot(v,y)%7 in (0,2,5)
 V=[v for v in product(range(7),repeat=dim) if dot(v,v)%7==1 and tuple((-i)%7 for i in v)>v and ok(v,a)and ok(v,b)]
 n=len(V);E=[sum(1<<j for j,y in enumerate(V) if ok(v,y))for v in V]
 # deterministic max clique by greedy independent-color classes bound, exhaustive branch.
 mod=(1<<n)-1;maxs=0;hits=0;ex=[]
 def step(Q,P):
  nonlocal maxs,hits,ex
  hits+=1
  rs=[];cr=[];i=0;s=P
  while s:
   i+=1;f=s
   while f:
    bit=f&-f; j=bit.bit_length()-1;rs.append(j);cr.append(i);s^=bit;f&=~(bit|E[j])
  for j,c in zip(reversed(rs),reversed(cr)):
   if len(Q)+c<=maxs:return
   p=P&E[j]
   if p:step(Q+[j],p)
   elif len(Q)+1>maxs:maxs=len(Q)+1;ex=Q+[j]
   P&=~(1<<j)
 step([],mod)
 print(dim,d,t,'cand',n,'nodes',hits,'max',2+maxs,flush=True)
 expected={(3,1,0):(7,5),(3,1,2):(5,5),(3,3,0):(2,4),(3,3,2):(4,4),(5,1,0):(203,15),(5,1,2):(217,15),(5,3,0):(238,9),(5,3,2):(224,9)}
 assert (n,2+maxs)==expected[dim,d,t]
 assert all(ok(x,y)for i,x in enumerate([a,b]+[V[j]for j in ex]) for y in ([a,b]+[V[j]for j in ex])[i+1:])
for dim in (3,5):
 for d in (1,3):
  for t in (0,2):scan(dim,d,t)

