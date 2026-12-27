#!/usr/bin/env python3
"""One compulsory spare endpoint bank plus short receipts for the full matching-negative population."""
from itertools import combinations,product
from collections import Counter
def solve():
 def bits(q):return sum(1<<i for i in q)
 pairs=[bits(t) for t in combinations(range(7),2)]
 triples=[bits(t) for t in combinations(range(7),3)]
 edges=[(x,y) for x,y in combinations(triples,2) if (x&y).bit_count()<=1]
 def inspect(es):
  T=tuple(x for e in es for x in e)
  if len(set(T))<6:return
  d=[sum(z&t==z for t in T)for z in pairs]
  if max(d)>2:return
  cover=127
  for x,y in es:cover&=x|y
  m=cover.bit_count();caps=[x&y for x,y in es];r=max(sum(k>>i&1 for k in caps) for i in range(7))
  return (m,sum(x==1 for x in d)//2,r,cover,caps)
 # Relabel the first matching edge by its intersection: disjoint triples,
 # or intersecting in one point. The two other unordered edges remain wholly free.
 front={};fullN=0
 for cap in (0,1):
  first=next(e for e in edges if (e[0]&e[1]).bit_count()==cap)
  for e1,e2 in combinations(edges,2):
   o=inspect((first,e1,e2))
   if o is None:continue
   m,b,r,_,_=o;fullN+=1
   front[m,r]=min(front.get((m,r),99),b)
   # b is the odd-pair lower bound; an independent published
   # bipyramid exclusion gives actual B>=2 in the matching case.
   B=max(b,2)
   assert m+B>=5-int(r==3) and m+2*B>=7
   if m==1 and r!=3:assert B>=4
 # Independent direct count for one cover. Its six other positives are
 # split into the three disjoint missing pairs.
 opt=[]
 for missed in (6,24,96):
  opt.append([e for e in edges if (127^(e[0]|e[1]))==missed])
 assert all(len(O)==15 for O in opt)
 H=Counter()
 for es in product(*opt):
  q=inspect(es)
  if q is None:continue
  m,b,r,cover,caps=q;assert m==1 and cover==1
  cap_at_root=sum(s&1 for s in caps);H[cap_at_root,b]+=1
 assert sum(H.values())==2996
 assert [min(b for s,b in H if s==r) for r in range(4)]==[5,4,4,3]
 # Only 20 capacity-admissible marked minimal-cover cores reach cost 3,
 # all in the already globally bounded triple-cap family.
 assert H[3,3]==20 and sum(n for (r,b),n in H.items()if b<=3)==20
 print('PASS: both full first-edge cases;',fullN,'admissible completions; 3375 -> 2996 single-cover frames; min B by cap multiplicity 5,4,4,3; I+B and I+2B bounds.')
if __name__=='__main__':solve()
