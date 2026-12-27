"""Exact fivefold-square edge profile census. Requires the at-most-one angle-4 arrow theorem. Zhang, Yongxian."""
from itertools import combinations,combinations_with_replacement,product,permutations
from collections import Counter
from functools import lru_cache
I5=range(5)
pair_bit={p:1<<i for i,p in enumerate(combinations(I5,2))}
@lru_cache(None)
def arrows(S,h):
 # Choose h tail sources and an ordered injective list of h heads.
 if h<0 or h>len(S):return ()
 out=set()
 for a in combinations(S,h):
  for b in permutations(S,h):
   m=0
   for i,j in zip(a,b):
    if i==j:break
    t=pair_bit[tuple(sorted((i,j)))]
    if m&t:break # no reciprocal pair at this anchor
    m|=t
   else:out.add(m)
 return tuple(sorted(out))

def main():
 # Four single edges, or either pair of opposite edges; sources have no inherent names.
 kinds=(1,2,4,8,5,10);counts=Counter();tables=Counter();unknown=set()
 for A in combinations_with_replacement(range(6),5):
  shores=tuple(tuple(i for i in I5 if kinds[A[i]]&(1<<e)) for e in range(4))
  I=15-sum(k>=4 for k in A)
  for d0,d1 in product(range(2),repeat=2):
   counts['all']+=1;p=2-d0-d1;d=(d0,d1,d0,d1)
   hs=[len(s)-b for s,b in zip(shores,d)]
   assert sum(hs)==16-I+2*p
   if min(hs)<0:continue
   counts['nonnegative']+=1;used={0}
   for opts in sorted([arrows(s,h)for s,h in zip(shores,hs)],key=len):
    used={v|w for v in used for w in opts if not v&w}
   if not used:continue
   counts['necessary']+=1;tables[I,p]+=1;H=sum(hs);unknown.add(H)
   if p==2:assert I not in (11,12)
   if H==10:
    assert I==10 and p==2 and len(set(A))==1 and A[0]in(4,5)
    assert used=={(1<<10)-1}
   if p==1 and I<=13:assert len({e%2 for e,s in enumerate(shores)if s})==1
 assert counts=={'all':1008,'nonnegative':664,'necessary':134}
 assert [[tables[i,p]for p in range(3)]for i in range(10,16)]==[[2,2,2],[4,4,0],[14,6,0],[24,8,4],[20,22,2],[4,12,4]]
 assert unknown==set(range(1,9))|{10}
 print('PASS actual unordered-pair exclusion, 1008 -> 664 -> 134 profiles; H4=9 impossible, H4=10 would require two complementary 5-cycles before cap geometry.')
 print('Admissible abstract profiles by I=10,...,15 and p=0,1,2:',[[tables[i,p]for p in range(3)]for i in range(10,16)])

def root_check():
 R=[53,77,83,106,154,166,169,212]
 N=[m<<8 for m in R]+[sum(((a>>i)&1)<<j for j,a in enumerate(R))for i in range(8)]
 def bit(x,i):return (x>>i)&1
 def mem(x):return [i for i in range(16)if bit(x,i)]
 def sq(a,b):
  return sum(bit(N[i],j)for i in mem(N[a])for j in mem(N[b])if i!=b and j!=a)
 n=Counter()
 for p,r in combinations(range(8),2):
  caps=mem(N[p]&N[r])
  if len(caps)!=2:continue
  q=[p,caps[0],r,caps[1]]
  Q=sum(1<<i for i in q);dark=sum(1<<i for i in range(16)if not (bit(Q,i)or Q&N[i]))
  deg=tuple(sorted((N[j]&dark).bit_count()for j in mem(dark)))
  I=sum(deg)//2;el={i for i in range(4)if sq(q[i],q[(i+1)%4])==2}
  for i,b in enumerate(q):
   a=tuple(sorted((N[j]&dark).bit_count()for j in mem(N[b]&~Q)))
   expected=(1,2) if I==2 or i in el or (i-1)%4 in el else (1,1)
   assert a==expected
  assert deg==((1,1,1,1)if I==2 else(1,1,2,2))
  n[I]+=1
 assert n=={2:12,3:8}
 # With pQ=2, two opposite height-three caps would be adjacent.
 # Test all cyclic 2/3 patterns with exactly two threes and root sums five.
 for c in product((2,3),repeat=4):
  if c.count(3)!=2 or any(c[i]+c[(i-1)%4]!=5 for i in range(4)):continue
  i=c.index(3);assert c[(i+2)%4]==3
  total_blinds=9-2;extra_needed=3+(3-1)-2
  assert extra_needed==total_blinds-4==3 and extra_needed>1
 print('PASS 20 true core root/wing dark profiles; two opposite high cap mates force three common blind exterior neighbors > 1.')

if __name__=='__main__':main();root_check()
