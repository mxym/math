from collections import defaultdict,Counter
from itertools import combinations, combinations_with_replacement as cwr, permutations,product
from functools import lru_cache
from pathlib import Path
import sys
stem=sys.argv[1]; m=23 if '-23-'in stem else 22;s=37 if m==23 else 35
T=[tuple(map(int,l.split()))for l in open(stem+'.typ')];pops=defaultdict(set)
for l in open(stem+'.pop'):
 t=[T[int(i)]for i in l.split()];L=[t0 for t0 in t if t0[3]==t0[4]==6 and t0[5]==4]
 M=[t0 for t0 in t if t0 not in L and t0[5]<7];H=[t0 for t0 in t if t0[5]>=7]
 pops[len(L),len(H)].add((tuple(sorted(t0[5]for t0 in H)),tuple(sorted(t0[5]for t0 in M))))
@lru_cache(None)
def perms(u):
 return tuple(sorted(set(permutations(u))))
@lru_cache(None)
def poss(h,o):
 return tuple(sum(1<<i for i in C)for C in combinations(range(h),o))
def genF(l,h):
 # Add 4-neighborhoods along HIGH orbits under the automorphisms of the previous ordered low-neighborhoods; interchanging lows is extra redundancy, not used.
 seen=set();base=[0]*h;Ls=[]
 def rec():
  if len(Ls)==l:
   # high permutation equivalence by sorted low-bit columns, additional low permutations not required
   q=tuple(sorted(base));
   if q not in seen:
    seen.add(q);yield tuple(Ls)
   return
  avoid=set()
  for N in poss(h,4):
   # every unordered multiset is attainable by nondecreasing labels, BUT never combine that requirement with domain quotient, so only quotient ordering-independent.
   k=tuple(sorted(base[i]for i in range(h)if N>>i&1))
   if k in avoid:continue
   avoid.add(k);x=1<<len(Ls)
   for i in range(h):
    if N>>i&1:base[i]+=x
   Ls.append(N);yield from rec();Ls.pop()
   for i in range(h):
    if N>>i&1:base[i]-=x
 yield from rec()
def p32(v):return v.bit_count()
def test(l,h,go=False):
 r=12-l;G=[0]*r;cnt=Counter();hist=Counter();seen=set();masks=list(range(h))
 def sub(q,k):
  for z in combinations([i for i in range(r)if q>>i&1],k):yield sum(1<<i for i in z)
 def run(d,full,M,ix):
  if ix==r:
   if any(d):return
   # actual lines at any medium/high t require >=2a_t-b_t edges amongst its full neighbours, plus complete ordinary diamonds. Verify fully labeled necessary domain with concrete 12 vertices afterward.
   G2=[b<<l for b in G]
   for i in range(h):G2[i]|= sum(1<<a for a,v in enumerate(full) if v>>i&1)
   GG=[v<<l for v in full]+G2
   def enough(v):
    nb=GG[v];c=nb.bit_count();inside=sum((GG[k]&nb).bit_count()for k in range(12)if nb>>k&1)//2
    # max avail at a site (forget exact e allowed); any different block has an unrepeated pair. Validate a type of correct full-degree with enough full edges AND 2a-b amongst the F.
    return any(t[5]==c and 2*t[3]-t[4]<=inside and t[3]-t[4]<=c*(c-1)//2-inside for t in T)
   if not all(enough(v)for v in range(l,12)):return
   cnt['H']+=1
   k=tuple(GG)
   # fallback to exact filtering later, retain some structural boards.
   if go:
    if k not in seen:seen.add(k);print('H',*k,flush=True)
   return
  if not d[ix]:run(d,full,M,ix+1);return
  adj=((1<<r)-1)^((1<<(ix+1))-1);rem=[i for i in range(ix+1,r)if not(G[ix]>>i&1)and d[i]]
  if len(rem)<d[ix]:return
  for cb in combinations(rem,d[ix]):
   old=d[ix];d[ix]=0;q=sum(1<<i for i in cb);G[ix]^=q
   for i in cb:d[i]-=1;G[i]^=1<<ix
   run(d,full,M,ix+1)
   for i in cb:d[i]+=1;G[i]^=1<<ix
   G[ix]^=q;d[ix]=old
 for full in genF(l,h):
  # canonicalize lows by their permutation using sorted column bitcodes (high vertices are unlabeled)
  masks=[sum(1<<a for a,v in enumerate(full)if v>>i&1)for i in range(h)];q=tuple(sorted(masks));
  if q in seen:continue
  for p in permutations(range(l)):
   seen.add(tuple(sorted(sum(1<<p[a]for a in range(l)if v>>a&1)for v in masks)))
  cnt['cl']+=1
  b=[v.bit_count()for v in masks]+[0]*(r-h)
  for i in range(r):G[i]=0
  for cl in full:
   for i in range(h):
    if cl>>i&1:G[i]|=cl^(1<<i)
  if sum(v.bit_count()for v in G)//2>s-4*l:continue
  for H,M in pops[l,h]:
   for D in perms(H):
    dx=[D[i]-b[i]-G[i].bit_count()for i in range(h)]
    if any(dx[i]<0 or D[i]-b[i]>=r for i in range(h))or any(j>=r for j in M):continue
    # medium labels are still symmetric; assign sorted degrees WLOG.
    run(dx+list(M),full,M,0)
 print('summary',l,h,cnt,flush=True)
for l,h in sorted(pops):
 test(l,h,True)
