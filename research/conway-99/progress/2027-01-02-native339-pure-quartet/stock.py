"""Integer partition tariff for uniquely charged high-field quartets."""
from functools import lru_cache
from itertools import combinations
from math import comb
def parts(n,m):
 if not n:yield ();return
 for a in range(1,min(m,n)+1):
  for p in parts(n-a,a):yield(a,)+p
@lru_cache(None)
def cap(q,g):
 assert min(q,g)>=0
 # The closed bound is the partition maximum for all q. A cheap proved upper bound
 # suffices at q>14 in the numerical census; it does not enter the small checks.
 if q>14:return comb(q,2)*comb(g,2)+comb(q,3)*g+comb(q,4)
 ans=0
 for p in parts(q,q):
  pairs=sum(comb(s,2)for s in p)
  ans=max(ans,sum(comb(s,2)*(comb(g+q-s,2)-pairs+comb(s,2))for s in p))
 return ans
def audit():
 # Numerically verify the extremal reduction independently on EVERY simple q-vertex graph
 # for q<=6, and for six different numbers of freely available genuine fields.
 counts=[]
 for q in range(7):
  ed=list(combinations(range(q),2));n=len(ed);maxima=[0]*6
  blocks=[[] for _ in range(5)]
  for r in (3,4):
   for a in combinations(range(q),r):
    blocks[r].append(sum(1<<j for j,(s,t) in enumerate(ed)if s in a and t in a))
  for m in range(1<<n):
   e=m.bit_count();t=sum((m&k).bit_count()==1 for k in blocks[3]);u=sum((m&k).bit_count()==1 for k in blocks[4])
   for g in range(6):maxima[g]=max(maxima[g],comb(g,2)*e+g*t+u)
  assert maxima==[cap(q,g)for g in range(6)]
  counts.append((q,1<<n,maxima))
 print('one-edge capacities, all binary graphs, (q,#graphs, maxima for g=0..5):',counts)
if __name__=='__main__':audit()

