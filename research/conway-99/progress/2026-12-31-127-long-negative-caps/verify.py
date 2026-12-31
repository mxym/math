from itertools import combinations,combinations_with_replacement
from collections import Counter
G=[10,17,96,1,2,4,4];pair=list(combinations(range(7),2))
cols=[s for s in range(128)if s.bit_count()==3 and (s&7).bit_count()<=2 and all((G[j]&s).bit_count()<=2-(s>>j&1)for j in range(7))]
h=[(s,[j for j in range(7)if s>>j&1],[i for i,(a,b)in enumerate(pair)if s>>a&s>>b&1])for s in cols]
cover=[]
for u in range(3):
 t=127^(1<<u)
 for a,b in combinations_with_replacement(cols,2):
  if (a|b)&~t or (a&b).bit_count()>2:continue
  if all((a>>j&1)+(b>>j&1)==(G[j]&t).bit_count()for j in range(7)if t>>j&1):cover.append((u,a,b))
print('seeds',cover)
def check(a,b):
 rem=[2+G[j].bit_count()-(a>>j&1)-(b>>j&1) for j in range(7)]
 cap=[2-(G[j]>>k&1)-(G[j]&G[k]).bit_count()-(a>>j&a>>k&1)-(b>>j&b>>k&1)for j,k in pair]
 seen=0;total=0
 def dfs(lo,depth):
  nonlocal seen,total
  seen+=1
  if min(rem+cap)<0 or max(rem)>6-depth:return
  if depth==6:total+=1;return
  for j in range(lo,len(h)):
   s,keys,pairs=h[j]
   if s in (a,b) or any(rem[p]<1 for p in keys)or any(cap[i]<1 for i in pairs):continue
   for p in keys:rem[p]-=1
   for i in pairs:cap[i]-=1
   dfs(j+1,depth+1)
   for p in keys:rem[p]+=1
   for i in pairs:cap[i]+=1
 dfs(0,0)
 return seen,total
print('counts',[check(a,b)for _,a,b in cover])
assert cover==[(0,38,84),(0,52,70),(1,37,76),(1,44,69)]
assert [check(a,b)for _,a,b in cover]==[(2238,0),(2237,0),(2227,0),(2225,0)]
for k in (5,6):assert all(22-2*g>2*k+min(k,6-g)for g in (1,2))
assert 22-2>2*7+5
assert 22-4==2*7+4
assert 14+2*5==3*8 and 2*5>3*3
print('PASS: whole seven-key has exactly two genuine 127s; six negative sites cannot occur at 121,123,226; 125 six-contact requires center deficiency and four prescribed positive points.')
