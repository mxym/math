# A six-cycle has at most three balanced triangle partners

Research progress, 2026-12-20. Zhang, Yongxian.

Call a triangle L a balanced partner of a specified simple six-cycle V if it is disjoint from V, each vertex of V sees exactly one point of L, and each point of L sees exactly two vertices of V. No premise on the remaining 90 points or on symmetries. Two such triangles already force a four-regular induced twelve-point core. Never can there be four partners.

Use centered marks u_i with Gram G=3I−A+J/9 and frame constant 7, or equivalently use G on graph coefficients and divide field squared norms by seven. Write u_U=∑_{i∈U}u_i. Each triangle has ||u_L||²=4. The ring has ||u_V||²≤10 (equality exactly if chordless) and (u_V,u_L)=18/9−6=−4. Distinct triangles have mutual product at most one, with equality exactly for disjoint anticomplete triangles: disjoint products are 1−(cross edges), and if they meet in one point their product is 3+1−4=0. The latter uses triangle uniqueness to forbid additional links. Every integer linear combination b of marks with coefficient sum 3 or 6 modulo nine has all evaluations f_i=(b,u_i) congruent to 1/3 or 2/3. Their sum is zero and squared sum 7||b||². Rounding between consecutive integers gives 7||b||²≥22.

For two partners L,M the vector u_V+u_L+u_M has squared norm ≤10+8−16+2=4 and coefficient sum 12. Any ring chord or failure of the two triangle sums to attain mutual product one costs at least two in squared norm, violating the rounding lower bound. Thus the ring is induced and all partners are pairwise disjoint and anticomplete.

Suppose there are four. Take b=2u_V+∑_{j=1}^4u_{L_j}. Its coefficient sum is 24, its squared norm 40+16−64+12=4. For the field f=(b,u_i), f_v=2/3 on V and f_p=−1/3 on the twelve partner sites. At a remaining vertex it is f=8/3−2d_V−d_P, where d_V,d_P count its neighbors in the two selected parts. The total rounding excess is
                       ∑ (f_i+1/3)(f_i−2/3) = 28−22 = 6.
A point seeing at least three ring vertices costs at least twelve by itself; none exists. A point seeing exactly two costs at least two. Hence at most three off-core points can see a pair of ring vertices. But the fifteen ring pairs require 30−6=24 common-neighbor incidences. Exactly six are supplied by the ring (each ring site sees two ring neighbors), and exactly twelve by the twelve partner sites, leaving six to be supplied off-core. Since none can supply more than one, this is impossible.

**What it removes before global search.** Each partner determines a perfect matching on the six ring sites. A pair at ring distance two is forbidden even for a single partner: if p sees v_i,v_(i+2), the middle site and p have three common neighbors (the endpoints and the middle site's own distinct neighbor in L). Thus only the six perfect matchings of the alternating parity bipartition K_3,3 are allowed. Each adjacent ring pair can be used at most once; an opposite pair at most twice. Taking unordered multisets of matchings up to the twelve dihedral relabelings gives respectively 3,5,4,2 locally admissible patterns for one,two,three,four partners. Direct integer checks on all pairs in their core confirm that all these patterns satisfy the local bound, so for four the two newly excluded configurations are not already rejected there. The accompanying verifier lists their matching representatives. This is a subconfiguration obstruction, not a determination of the existence of the 99 graph.

For a transversal six-cycle around a root T, T itself is one partner, using all three opposite pairs. At most two further triangles of any matching pattern can partner it, even if other transversal cycles elsewhere are long. In particular the two alternating cap triples, when both occur, exhaust the possible additions.

## Reproduce the local enumeration

Save as `six_cycle.py` and run `python3 six_cycle.py`. The final contradiction above is analytical and does not require this enumeration.

```python
from itertools import combinations,combinations_with_replacement
from collections import Counter
def match(u):
 if not u:yield ();return
 for i,x in enumerate(u[1:],1):
  for m in match(u[1:i]+u[i+1:]):yield ((u[0],x),)+m
ms=list(match(tuple(range(6))))
def canonical(B):
 return min(tuple(sorted(tuple(sorted(tuple(sorted(((r+sg*i)%6,(r+sg*j)%6)))for i,j in M))for M in B))for r in range(6)for sg in (-1,1))
def adj(B):
 n=6+3*len(B);N=[set()for _ in range(n)]
 def edge(i,j):N[i].add(j);N[j].add(i)
 for i in range(6):edge(i,(i+1)%6)
 for k,M in enumerate(B):
  for i,j in combinations(range(6+3*k,9+3*k),2):edge(i,j)
  for l,(i,j)in enumerate(M):edge(6+3*k+l,i);edge(6+3*k+l,j)
 return N
total=[]
for m in (1,2,3,4):
 reps=[]
 for B in combinations_with_replacement(ms,m):
  if canonical(B)!=B:continue
  counts=Counter(pair for M in B for pair in M)
  if any((j-i)%2==0 or k>1+int(j-i==3) for (i,j),k in counts.items()):continue
  N=adj(B)
  assert all((j in N[i])+len(N[i]&N[j])<=2 for i,j in combinations(range(len(N)),2))
  reps.append(B)
 total.append(len(reps))
 print(m,len(reps),reps)
assert total==[3,5,4,2]
```
