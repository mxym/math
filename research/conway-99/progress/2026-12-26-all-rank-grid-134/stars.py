from itertools import combinations,permutations,product
from collections import Counter,defaultdict
from functools import lru_cache
from pathlib import Path
import sys,pickle
@lru_cache(None)
def match(V):
 if not V:return [()]
 a,*rest=V;return [((a,b),)+p for b in rest for p in match(tuple(y for y in rest if y!=b))]
def gen(d):
 n=4*d;out=defaultdict(set);ss=tuple(range(2*d));cc=tuple(range(4));ii=list(combinations(cc,2));m=1<<(4*d)
 def near(x):return (1<<(n+((x//2)&1)))|(1<<(n+2+2*(x//4)+(x&1)))
 C=[near(x)for x in range(n)];nr=len(C);idx=[(a,b)for a,b in combinations(range(n),2)if C[a]&C[b]];opp=[tuple(4*(u//2)+u%2+2*i for u in ss)for i in(0,1)]
 for A0,A1 in product(match(ss),repeat=2):
  h=[0]*n
  for b,M in enumerate((A0,A1)):
   for a,c in M:
    i,j=opp[b][a],opp[b][c];h[i]|=1<<j;h[j]|=1<<i
  for v in permutations(ss):
   a=h[:]
   for i,j in enumerate(v):
    p,q=opp[0][i],opp[1][j];a[p]|=1<<q;a[q]|=1<<p
   # Common neighbour budgets of actual star sites and all their near anchors
   if any((a[i]&a[j]).bit_count()+1>2-((a[i]>>j)&1)for i,j in idx):continue
   if any(((a[i]>>(4*(i//4)))&(10 if i%2==0 else 5)).bit_count()>1 for i in range(n)):continue
   masks=[15<<(4*i)for i in range(d)]
   st=[];gram=[]
   for t in range(d):
    U=range(4*t,4*t+4);x=[tuple(2*(t==j)-(a[u]&masks[j]).bit_count()for j in range(d))for u in U];g=tuple(map(sum,zip(*x)))
    if g[t]not in (2,4,6,8):break
    gram.append(g)
    # *Unordered* four projections; global tile compatibility still requires one true common multiset.
    st.append(tuple(sorted(x)))
   else:out[tuple(gram)].add(tuple(st))
 return dict(out)

@lru_cache(None)
def star(d):return gen(d)
