from glue22 import *
from math import prod
from ordinary import A as C8
FA=defaultdict(set)
# Only one ordered orientation of delta, but all C8 root assignments with these signs.
for x in range(8):
 for y in range(8,16):
  if C8[x]>>y&1:continue
  p=[v for v in range(8)if C8[y]>>v&1];n=[v for v in range(8,16)if C8[x]>>v&1]
  px=[v for v in range(8)if v not in p and v!=x];nx=[v for v in range(8,16)if v not in n and v!=y]
  for pt,nt in product(permutations(p),permutations(n)):
   center=tuple(mask(C8[u],nt)for u in pt)
   for ps,ns in product(permutations(px),permutations(nx)):
    tr=tuple(mask(C8[u],ns)for u in ps)
    FA[center,tr].add(tuple(mask(C8[u],nt)for u in ps)+tuple(mask(C8[u],pt)for u in ns))
def permB(a,R):
 by=defaultdict(list)
 for j,w in enumerate(R):by[w].append(j)
 for p,t in zip(per,pm):
  v=[t[w]for w in a]
  if sorted(v)!=sorted(R):continue
  A=[by[w] for w in v]
  for m in product(*A):
   if len(set(m))==6:yield m,p
def count(k,A,S,T,i):
 bank,rp,rm,R=comp(k,A,i)
 # rp are delta positives in B negative, rm are delta negatives in B positive
 ptip=[x for x in range(11)if A[x]>>i&1];ntip=ids(A[i],11)
 center=tuple(mask(A[u],ntip)for u in ptip)
 PS=sum(1<<u for u in (ptip+[i]+[22,23,24]));MS=sum(1<<u for u in (list(11+x for x in ntip)+[11+i]+[25,26,27]))
 PB=sum(1<<u for u in ([11+x for x in rm]+[22,23,24]));MB=sum(1<<u for u in (rp+[25,26,27]))
 K=range(28);base=S.copy()+T.copy()+[0]*6
 for u in range(11):
  base[u]|=A[u]<<11;base[11+u]=(T[u]<<11)+sum((z>>u&1)<<j for j,z in enumerate(A))
 def hit(G,u,v):G[u]|=1<<v;G[v]|=1<<u
 ntry=0;valid=set();seen=set()
 for g,p,n in bank:
  V=G[g];px,nx=ids(p,9),ids(n,9);pr,nr=ids(511^p,9),ids(511^n,9)
  a=tuple(mask(V[v],nr)for v in pr);tr=tuple(mask(V[v],nx)for v in px)
  w=FA[center,tr]
  if not w:continue
  for mp,mn in permB(a,R):
   pc=[(22+j,rp[mn[h]])for j,u in enumerate(px)for h,v in enumerate(nr)if V[u]>>v&1]
   nc=[(25+j,11+rm[mp[h]])for j,v in enumerate(nx)for h,u in enumerate(pr)if V[u]>>v&1]
   pp=[(22+j,25+h)for j,u in enumerate(px)for h,v in enumerate(nx)if V[u]>>v&1]
   parent=base.copy()
   for u,v in pc+nc+pp:hit(parent,u,v)
   for weig in w:
    row=parent.copy()
    for j,z in enumerate(weig):
     for t in ids(z,4):hit(row,22+j,11+ntip[t]if j<3 else ptip[t])
    key=tuple(row)
    if key in seen:continue
    seen.add(key);ntry+=1
    if any((u&f).bit_count()-(u&m).bit_count()!=4*((m>>j&1)-(f>>j&1)) for j,u in enumerate(row)for f,m in ((PS,MS),(PB,MB))):continue
    if any((row[u]&row[v]).bit_count()>2-(row[u]>>v&1)for u,v in combinations(K,2)):continue
    valid.add(key)
 return ntry,valid
