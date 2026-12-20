from itertools import permutations,product
from collections import Counter

P=list(permutations(range(3)))
X=(1,2,3,4,5);Y=(0,3,3,4,4)
def each(t):
 rowsets=[X if i<t else Y for i in range(5)]
 cnt=[[v.count(c) for c in range(6)] for v in rowsets]
 opt=[]
 for i in range(5):
  rr=sorted({p for p in permutations(rowsets[i]) if all(cnt[j][a] for j,a in enumerate(p))})
  opt.append(rr)
 first={tuple(sorted(p[:t])+sorted(p[t:])) for p in opt[0]}
 def dfs(rows):
  i=len(rows)
  if i==4:
   last=tuple(next(k for k,q in enumerate(c) if q) for c in cnt)
   if sorted(last)!=list(rowsets[i]):return
   if i>1 and i!=t and i-1!=0 and rows[-1]>last:return
   yield tuple(rows+[last]);return
  for p in (first if not i else opt[i]):
   if i>1 and i!=t and rows[-1]>p:continue
   if any(not cnt[j][a] for j,a in enumerate(p)):continue
   for j,a in enumerate(p):cnt[j][a]-=1
   yield from dfs(rows+[p])
   for j,a in enumerate(p):cnt[j][a]+=1
 yield from dfs([])
def purecheck():
 quotas=Counter(tuple(sorted(x)) for x in product(range(6),repeat=5) if all(sum(P[z][i]==j for z in x)==(1 if i==j else 2) for i in range(3) for j in range(3)))
 assert quotas==Counter({X:120,Y:30})
 for t in (0,3,4,5):
  ct=Counter()
  for rows in each(t):
   # Map an actual source stripe (a,h) to its five target stripes.
   contacts=[{3*b+P[rows[a][b]][h] for b in range(5)} for a,h in product(range(5),range(3))]
   value=sum(len(u&v)**2 for u in contacts for v in contacts)
   ct[value]+=1;assert value!=1035
  print('X rows',t,'charts',sum(ct.values()),'trace histogram',sorted(ct.items()))
if __name__=='__main__':purecheck()
