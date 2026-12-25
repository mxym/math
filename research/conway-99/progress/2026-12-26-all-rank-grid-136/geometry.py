from ledger import *
from itertools import permutations
from functools import lru_cache
@lru_cache(None)
def intern(degs):
 out=[];es=list(combinations(range(4),2))
 for m in range(64):
  adj=[0]*4
  for k,(i,j) in enumerate(es):
   if m>>k&1:adj[i]|=1<<j;adj[j]|=1<<i
  if tuple(x.bit_count()for x in adj)!=degs:continue
  if any((adj[i]&adj[j]).bit_count()>2-((adj[i]>>j)&1)for i,j in es):continue
  out.append(tuple(adj))
 return tuple(out)
@lru_cache(None)
def bip(d1,d2):
 opts=[list(combinations(range(4),d)) for d in d1]
 return tuple(tuple(sum(1<<i for i in s)for s in w)for w in product(*opts)if tuple(sum(j in row for row in w)for j in range(4))==d2)
def states(z,w):
 for p in sorted(set(permutations(z))):
  for a in intern(tuple(2-dot(w,b)for b in p)):
   if any((a[i]&a[j]).bit_count()+(int(i//2==j//2)+int(i%2==j%2))>2-((a[i]>>j)&1)for i,j in combinations(range(4),2)):continue
   yield p,a
def validate(adj):
 return all((adj[i]&adj[j]).bit_count()<=2-((adj[i]>>j)&1)for i,j in combinations(range(len(adj)),2))
def oneleg(B,i):
 l=(0,i);r=(1,i);L=list(states(B[T.index(l)],E[l]));R=list(states(B[T.index(r)],E[r]))
 out=[]
 for (s,a),(t,b)in product(L,R):
  d=tuple(-dot(E[r],z)for z in s);f=tuple(-dot(E[l],z)for z in t)
  for mat in bip(d,f):
   opp=tuple(sum(((m>>j)&1)<<k for k,m in enumerate(mat))for j in range(4))
   aa=[a[j]|(mat[j]<<4)for j in range(4)]+[(b[j]<<4)|opp[j]for j in range(4)]
   if any((v&(0x55 if j%2==0 else 0xaa)).bit_count()!=1 or (v&(0xaa if j%2==0 else 0x55)).bit_count()!=1 for j,v in enumerate(aa)):continue
   # Mandatory three true anchor pairs, two hubs and shared leg (no root in this reduced core)
   near=([8+(j%4)//2+2*(j//4) for j in range(8)], [12+j%2 for j in range(8)])
   adj=aa+[0]*6
   for j in range(8):
    for nb in (near[0][j],near[1][j]):adj[j]|=1<<nb;adj[nb]|=1<<j
   for j in range(8,14):adj[j]|=1<<(j^1)
   if validate(adj):out.append((s,t,tuple(aa)))
 return sorted(set(out))
def reindex(leg,fb0,fb1,fc):
 s,t,aa=leg;p=[(i^(2*(fb0,fb1)[i//4]+fc)) for i in range(8)]
 return tuple(s[p[i]]for i in range(4)),tuple(t[p[i]-4]for i in range(4,8)),tuple(sum(((aa[p[i]]>>p[j])&1)<<j for j in range(8))for i in range(8))
def normal(L,idx):return sorted({min(reindex(g,*b)for b in (product(range(2),repeat=3)if idx==0 else ((0,0,0),(0,0,1))))for g in L})
def hz(L):
 z=tuple(L[0])+tuple(L[1]);return tuple(sum(z[i][k]for i in (j,j+1))for j in (0,4)for k in range(2))
def construct(B):
 l=[normal(oneleg(B,i),i-2)for i in range(2,5)];g=[defaultdict(list)for _ in l]
 for i,ll in enumerate(l):
  for j,s in enumerate(ll):g[i][hz(s)].append(j)
 matches=[]
 for a,x in g[0].items():
  for b,y in g[1].items():
   match=tuple(-p-q for p,q in zip(a,b))
   for i,j,k in product(x,y,g[2].get(match,[])):matches.append((i,j,k))
 return l,matches
