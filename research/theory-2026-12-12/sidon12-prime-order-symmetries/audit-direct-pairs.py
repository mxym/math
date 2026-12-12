# Direct physical pair masks, avoiding any p-cycle compression.
from itertools import combinations
from math import isqrt
from collections import Counter
def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
orders={}
for i in range(1,13):
 for p in range(5,(1<<i),2):
  if ((1<<i)-1)%p==0 and prime(p):orders.setdefault(p,i)
assert orders=={5:4,7:3,11:10,13:12,17:8,23:11,31:5,73:9,89:11,127:7}
print('ORDERS',sorted(orders.items()))
def mult(a,b,poly):
 w=0
 while b:
  if b&1:w^=a
  a<<=1;b>>=1
  if a>=1<<(poly.bit_length()-1):a^=poly
 return w
def fm(a,n,poly):
 ans=1
 for _ in range(n):ans=mult(a,ans,poly)
 return ans
def valid(a):
 return len(set(a))==len(a) and len({x^y for x,y in combinations(a,2)})==len(a)*(len(a)-1)//2
def packet(p,h):
 ans=[]
 for v in p:
  for i in range(7):
   x=sum(mult((v>>(3*j))&7,fm(2,i if j<h else (7-i)%7,11),11)<<(3*j) for j in range(4))
   ans.append(x)
 return ans
P=packet([65,520,72,522,582,590,755,796,805],2)+[0];assert len(P)==64 and valid(P)
assert [packet([x],1)[0] for x in [9,65,513]]==[9,65,513]
print('P7_POSITIVE',len(P),'projected-case-counts',[(a,k-a) for k in range(1,5) for a in range(k//2+1)])
def check(p,poly,target,example,H):
 d=orders[p];M=1<<d
 chart=[];v=1
 for k in range(M-1):chart.append(v);v=mult(2,v,poly)
 assert set(chart)==set(range(1,M)) and v==1
 subgroup=chart[::(M-1)//p]
 assert len(subgroup)==p
 def word(x,h):return tuple(mult(x,v,poly)|h<<d for v in subgroup)
 if example:
  ex=[h<<d for h in H]+[v for x,h in example for v in word(x,h)]
  assert valid(ex) and len(ex)=={11:58,23:48}[p]
  print('POSITIVE',p,len(ex))
 # Deliberately allow two differently labelled copies of the same moving projection.
 seen=set();bank=[]
 for x in range(1,M):
  if x in seen:continue
  seen.update(word(x,0))
  for h in range(4096//M):bank.append(word(x,h))
 def mark(edges):
  x=0
  for a,b in edges:
   t=a^b
   if not t or (1<<t)&x:return None
   x|=1<<t
  return x
 assert bank[0]==word(1,0)
 start=mark(combinations(bank[0],2))
 pool=[]
 for r in bank[1:]:
  m=mark(combinations(r+bank[0],2))
  if m is not None:pool.append((r,m^start))
 print("POOL",p,len(pool))
 # Cache only literal physical XOR sets, not their orbit representatives.
 cross={}
 def try_cross(a,b):
  k=(a[0],b[0])
  if k not in cross:cross[k]=mark((x,y) for x in a for y in b)
  return cross[k]
 nodes=Counter();leaves=[]
 def rec(t,sets,used,de):
  nodes[de]+=1
  if de==target:
   assert valid(sets);leaves.append(sets)
   return
  for i,(z,q) in enumerate(t):
   if de+(len(t)-i)<target:return
   nn=[];used1=used|q
   for r,m in t[i+1:]:
    if q&m:continue
    y=try_cross(z,r)
    if y is not None and not (y&(used1|m)):nn.append((r,y|m))
   rec(nn,sets+z,used1,de+1)
 rec(pool,bank[0],start,1)
 assert len(leaves)==(p==13)
 if p==13:
  A=leaves[0]
  assert set(A)==set(chart[::63])
  L={a^b^c for a,b,c in combinations(A,3)}
  assert set(range(M))-L-set(A)=={0} and valid(A+(0,))
  print("ADDITIONS",len(L),len(A),0)
 print('DIRECT PHYSICAL',p,[nodes[i] for i in range(1,target+1)])
check(11,1033,6,[(1,0),(2,0),(38,1),(73,2),(209,3)],[0,1,2])
check(13,4179,5,[],[])
check(23,2053,3,[(1,0),(6,1)],[0,1])
print("INDEPENDENT_RAW_COMPLETE")
