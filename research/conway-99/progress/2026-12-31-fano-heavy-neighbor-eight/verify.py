"""Exact rooted Fano square packing and complete rank-six angle-gram enumeration."""
from collections import Counter
from itertools import combinations,permutations,product
from functools import lru_cache
p7=range(1,8); sq=[frozenset([a,b]+[7+x for x in p7 if (x&a).bit_count()%2 and (x&b).bit_count()%2])for a,b in combinations(p7,2)]
edges=[(i,7+y)for i in p7 for y in p7 if (i&y).bit_count()%2];bad=[sum(1<<j for j,s in enumerate(sq)if set(e)<=s)for e in edges];assert len(set(bad))==28 and all(x.bit_count()==3 for x in bad)
# In a heavy pair, one private root on each shore is blind to the other field.
def private(S):
 a,b=sorted(t for t in S if t<=7);u,v=sorted(t-7 for t in S if t>7)
 return {a^b,7+(u^v)}
counts=Counter()
for S,T in permutations(sq,2):
 if S & T:continue
 c=private(S)&T;d=private(T)&S
 assert len(c)==len(d)==1
 i,j=c.pop(),d.pop()
 assert (i<=7)!=(j<=7)
 counts[i<=7,j<=7]+=1
assert counts=={(False,True):84,(True,False):84}
his=[0]*22;pool=set()
def pack(i,m,n):
 his[n]+=1
 if n==9:pool.add(m)
 for j in range(i,21):
  z=m|(1<<j)
  if not any(z&t==t for t in bad if t>>j&1):pack(j+1,z,n+1)
pack(0,0,0);assert his==[1,21,210,1302,5481,16191,33642,48198,45696,26789,8736,1344,70]+[0]*9
grp=set()
for b in permutations(p7,3):
 if b[0]^b[1]==b[2]:continue
 g=[(b[0]if u&1 else 0)^(b[1]if u&2 else 0)^(b[2]if u&4 else 0)for u in range(8)]
 dual=[next(i for i in range(8)if all(((i&g[x]).bit_count()-(u&x).bit_count())%2==0 for x in (1,2,4)))for u in range(8)]
 for sw in (0,1):
  f=lambda x:g[x]+7*sw if x<=7 else dual[x-7]+7*(1-sw)
  grp.add(tuple(sq.index(frozenset(f(x)for x in s))for s in sq))
assert len(grp)==336
orbits=[]
while pool:
 m=min(pool);idx=[j for j in range(21)if m>>j&1];orb={sum(1<<g[i]for i in idx)for g in grp};assert orb<=pool;pool-=orb;orbits.append((idx,len(orb)))
assert sum(k for _,k in orbits)==26789;print("nine orbits",len(orbits),flush=True)
W=list(product(range(7),repeat=4));n=len(W)
def q(x):return (x[0]*x[0]+x[1]*x[1]+x[2]*x[2]+3*x[3]*x[3])%7
Q=lambda i,j:q(tuple(a-b for a,b in zip(W[i],W[j])))
@lru_cache(None)
def neighborhood(i):
 masks=[bytearray((n+7)//8)for _ in range(3)]
 for j in range(n):
  u=Q(i,j)
  for z,dom in enumerate(((2,4),(3,5),(3,))):
   if u in dom:masks[z][j//8]|=1<<(j%8)
 return tuple(int.from_bytes(z,'little')for z in masks)
def domain(S):
 n=len(S);inters=lambda i,j:len(sq[i]&sq[j])
 I=[[inters(i,j)for j in S]for i in S]
 # Deterministic order for fast search; every labeled point is retained.
 order=list(max(permutations(range(n),3),key=lambda t:tuple(sorted(I[i][j] for i,j in combinations(t,2)))+(I[t[0]][t[1]],)))
 while len(order)<n:order.append(max((i for i in range(n)if i not in order),key=lambda i:tuple(sorted((I[i][j]for j in order),reverse=True))))
 S=[S[i]for i in order];I=[[inters(i,j)for j in S]for i in S];assert I[0][1]==2
 Y=[0,next(i for i,x in enumerate(W)if q(x)==3)]
 cand=[neighborhood(Y[0])[I[0][j]]&neighborhood(Y[1])[I[1][j]] for j in range(2,n)]
 sm=set();hits=0
 def search(V,A):
  nonlocal hits
  if not A:
   a=tuple({2:-1,3:2,4:-2,5:1}[Q(i,j)]for k,j in enumerate(V)for i in V[:k]);sm.add(a);hits+=1;return
  k=len(V);m=A[0]
  while m:
   b=m&-m;m-=b;y=b.bit_length()-1;new=[z&neighborhood(y)[I[k][t]]for t,z in enumerate(A[1:],k+1)]
   if all(new):search(V+[y],new)
 search(Y,cand)
 keep=[]
 for J in sm:
  if not any(len(idx:=[i for i,t in enumerate(S) if p in sq[t]])==4 and all(J[j*(j-1)//2+i]==1 for i,j in combinations(idx,2)if I[i][j]==1)for p in range(1,15)):keep.append(J)
 print('squares',S,'assignments',hits,'signed',len(sm),'post-local',len(keep),flush=True)
 return hits,len(sm),len(keep)
out=[domain(S)for S,m in orbits]
assert len(out)==103 and Counter(out)=={(0,0,0):102,(1344,2,0):1}
print("PASS 168 ordered pairs of disjoint squares; 26789 packings / 103 orbits / 1344 normalized assignments / two signed Grams / zero rooted survivors")
