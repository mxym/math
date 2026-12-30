from itertools import combinations,product
from collections import Counter
from math import comb
# (edge count, number of internal 4-hubs, number of exterior 6s, exterior 4s)
# Interior 4-hubs have four mutually private 2-arms.
rows=[]
for x in range(3):
 for b in range(11-5*x):
  L=4*x+b;deg=[4]*x+[2]*L+[0]*(10-x-L);e=sum(deg)//2
  for u,v in product(range(6),range(2)):
   if 4*(u+x)+12*v!=20-e:continue
   if v and deg.count(0)<6:continue
   if e==0 and v:continue # two remaining 4-hits forced on same four isolated O sites
   if e==4 and v:continue # one 4-hit outside sees all C4, adds a third common neighbor
   if e==8 and x and u==2 and v==0:continue # three isolated O sites all see both outside highs
   rows.append((e,x,L,deg.count(0),u,v))
assert sorted(rows)==[(0,0,0,10,5,0),(4,0,4,6,4,0),(8,0,8,2,3,0),(12,2,8,0,0,0)]
def partitions(n,lo=3):
 if not n: yield ()
 for a in range(lo,n+1):
  for rest in partitions(n-a,a):yield (a,)+rest
assert list(partitions(8))==[(3,5),(4,4),(8,)]
# Generate the three matching classes on the eight arms, verifying the fixed real graph counts.
def mat(S):
 if not S: yield (); return
 a=min(S)
 for b in sorted(S-{a}):
  for m in mat(S-{a,b}):yield ((a,b),)+m
C=Counter();seen=set();triples=set()
for M in mat(set(range(2,10))):
 E=set(M)|{(0,x) for x in range(2,6)}|{(1,x)for x in range(6,10)}
 Ns=[{y if x==i else x for x,y in E if i in (x,y)} for i in range(10)]
 h=sum(x<6<=y for x,y in M);C[h]+=1
 for bits in range(1024):
  P={x for x in range(10)if bits>>x&1}
  t=len(P);j=len(P&{0,1});ep=sum(x in P and y in P for x,y in E)
  I=[4+2*(1 if x in P else -1)+len(P&S)-len(S)//2 for x,S in enumerate(Ns)]
  assert sum(I)==8+6*t+2*j and sum(I[x]for x in P)==5*t+2*ep-j
  hip=sum(I)//2; pp=sum(I[x] for x in P)-hip
  assert 17+t-hip==13-2*t-j and pp==2*t+2*ep-2*j-4
  if 17+t-hip>=4 and pp>=0 and t>=2:seen.add(t)
  if 0 in P or not Ns[0]<=P:continue
  k=len(Ns[1]&P);ep=int(1 in P);W=[1 if x in P else -3 if x==0 else -1 for x in range(10)]
  I=[(8+4*W[i]+sum(W[x]for x in n))//2 for i,n in enumerate(Ns)]
  assert (16+t)-sum(I)//2==8-2*k-3*ep
  if (16+t)-sum(I)//2>=4:triples.add((ep,k,t,83-6*t))
assert C=={0:9,2:72,4:24} and seen=={2,3,4}
assert triples=={(0,0,4,59),(0,1,5,53),(0,2,6,47),(1,0,5,53)}
print('weight ten | 4 numerical shapes / 8 induced types | exterior 4-hits 5,4,3,0 | 105 matchings /',dict(C),'| no triple t=2,3,4 | single triple',sorted(triples))
