from itertools import permutations,combinations,product
from collections import Counter
from functools import lru_cache
import sys
# tips L use masks in 1,2,4,3,5,6; right are shifted three bits. No same-side triple.
typ=[3,5,6,1,1,2,2,4,4];count=Counter([3,1,1,1,2,2,2]);need=[[2,2,2],[2,2,2]]
aut=[]
for b in permutations([2,3,4]):
 for a in permutations([0,1]):
  p=a+b;aut.append([sum(1<<p[i] for i in range(5)if x>>i&1)for x in range(32)])
def ckey(cols):return min(tuple(sorted(g[x]for x in cols))for g in aut)
C=set();stage=Counter()
def run(r,tys,free,A):
 if r==9:
  if any(any(row)for row in A):return
  exp=list(tys)+list(free.elements());ep=14-len(exp)
  if ep<0:return
  C.add(ckey(exp+[0]*ep));return
 R=typ[r]
 for L in [0,3,1,2]:
  if L and not free[L]:continue
  if r and typ[r]==typ[r-1]and L<tys[-1]%4:continue
  z=[(i,j)for i in range(2)for j in range(3)if (L>>i)&(R>>j)&1]
  if any(not A[i][j]for i,j in z):continue
  if L:free[L]-=1
  for i,j in z:A[i][j]-=1
  run(r+1,tys+[L+(R<<2)],free,A)
  for i,j in z:A[i][j]+=1
  if L:free[L]+=1
run(0,[],count.copy(),need)
print('column types',len(C),file=sys.stderr,flush=True)
def canon(M):return min(tuple(sorted(tuple(sorted((g[a],g[b])))for a,b in M))for g in aut)
def match(cols):
 if not cols:yield ();return
 a=cols[0];seen=set()
 for i,b in enumerate(cols[1:],1):
  if a&b or b in seen:continue
  seen.add(b)
  for v in match(cols[1:i]+cols[i+1:]):yield ((a,b),)+v
M=set()
for cols in sorted(C):
 for m in match(cols):
  # Four-tip +2 weak pairs must have actual mate across the exclusive triples.
  def cross(i,j):return any((a>>i)&(b>>j)&1 or (b>>i)&(a>>j)&1 for a,b in m)
  if any(not cross(i,j) for i,j in [(0,1)]+list(combinations(range(2,5),2))):continue
  M.add(canon(m))
print('mate types',len(M),file=sys.stderr,flush=True)
for m in sorted(M):
 ss=[{j for j,z in enumerate(sum((tuple(v)for v in m),()))if z>>i&1}for i in range(5)]
 assert all(len(s)==4 for s in ss)
 pos=set(tuple(sorted((x,y)))for s in ss for x,y in combinations(s,2))
 choices=[]
 for s in ss:
  a,b,c=[2*p for p in range(7)if not ({2*p,2*p+1}&s)]
  opt=[]
  for j,k,l in product(range(2),repeat=3):
   ns=tuple(tuple(sorted(t))for t in ((a^j,b^k),(a^j^1,c^l),(b^k^1,c^l^1)))
   if not pos.intersection(ns):opt.append(ns)
  choices.append(opt)
 def go(q,used,ns):
  if q==5:
   stage['signed']+=1
   if '--emit' in sys.argv:print([0,0,0,0,[[2*i,2*i+1]for i in range(7)],[sum(1<<x for x in s)for s in ss],ns])
   return
  for z in choices[q]:
   if not used.intersection(z):go(q+1,used|set(z),ns+[z])
 before=stage['signed'];go(0,set(),[])
 if stage['signed']>before:stage['hosts']+=1
print(stage,file=sys.stderr)
