"""No three dry a=3 123/Fano payments on a light triangle. Standard library only."""
from collections import Counter
from itertools import combinations
pts=tuple(range(6)); pairs=list(combinations(pts,2))
def catalog(j):
 A={0,1,2};B={3,4,5} if j==0 else {0,3,4}
 cap=[2-int(set(q)<=A)-int(set(q)<=B)for q in pairs]
 rem=[6-int(i in A)-int(i in B)for i in pts]; rows=[]
 def rec(seq):
  r=len(seq)
  if r==15:
   if not any(rem):rows.append(tuple(seq))
   return
  i,k=pairs[r]
  for x in range(min(cap[r],rem[i],rem[k])+1):
   rem[i]-=x;rem[k]-=x
   if all(rem[u]<=sum(cap[e]for e in range(r+1,15)if u in pairs[e])for u in pts):rec(seq+[x])
   rem[i]+=x;rem[k]+=x
 rec([]);return rows
def submask(points):
 return sum(1<<i for i in points)
def BITS(n):return tuple(i for i in range(n.bit_length())if n>>i&1)
def runboard(j,seq):
 nps=[7,56 if j==0 else 25]+[submask(q)for q,r in zip(pairs,seq)for _ in range(r)];assert len(nps)==17
 neigh=[submask(t for t,x in enumerate(nps) if x>>k&1)for k in pts]
 parent3=[submask(s)for s in combinations(pts,3)]; paid=set()
 for A in parent3:
  required=submask(i for i,ps in enumerate(nps)if (ps&A).bit_count()>=2)
  if (required&3).bit_count()!=1 or required.bit_count()>4:continue
  for extra in combinations((k for k in range(2,17)if not required>>k&1),4-required.bit_count()):
   B=required|submask(extra)
   if any((neigh[p]&B).bit_count()>1 for p in BITS(A^63)):continue
   wp=submask(p for p in BITS(A^63)if not neigh[p]&B)
   unvis=submask(i for i,ps in enumerate(nps)if not B>>i&1 and not(ps&A))
   masks=[nps[i]&A for i in BITS(B)]
   is_independent=(0 not in masks and len(set(masks))==4)
   is_line=all(x.bit_count()in (0,2)for x in masks) and masks.count(0)<=1 and max(Counter(masks).values())<=2
   if not is_independent and not is_line:continue
   for u in BITS(unvis):
    wm=unvis^(1<<u)
    if (wm&3)==3 or any(nps[i]&wp for i in BITS(wm)):continue

    paid.add((A,B))
 ls=sorted(paid);possible={}
 for i,(a,b)in enumerate(ls):
  mask=0
  for v,(t,z)in enumerate(ls[:i]):
   if (a&t).bit_count()!=1 or (b&z).bit_count()!=1:continue
   if not nps[(b&z).bit_length()-1]&(a&t):continue

   mask|=1<<v
  possible[i]=mask
 nc=0
 for i in range(len(ls)):
  for v in BITS(possible[i]):
   for k in BITS(possible[i]&possible[v]):
    if ls[i][0]&ls[v][0]&ls[k][0] or ls[i][1]&ls[v][1]&ls[k][1]:continue
    nc+=1
 return len(paid),nc

for j,g in [(0,334),(1,310)]:
 rows=catalog(j);assert len(rows)==g and len(set(rows))==g
 bets=[runboard(j,seq) for seq in rows]
 assert sum(v for v,n in bets)==(5460 if j==0 else 4176)
 assert all(n==0 for _,n in bets),[i for i,v in enumerate(bets)if v[1]]
 print('PASS j=',j,'complete named parent multiplicity boards',g,'total retained single contact choices',sum(v for v,n in bets),'light dry triples',sum(n for v,n in bets))
