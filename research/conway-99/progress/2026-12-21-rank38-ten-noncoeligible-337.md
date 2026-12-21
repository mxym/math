# At most ten pairwise non-coeligible 337 residual lines at rank 38

Zhang, Yongxian

At Seidel rank 38 use the six-dimensional nonsingular native constituent over F7 and the corrected centered 337 evaluations from the existing rank-38 two-extension calculation. Its determinant is a square. By classification of nonsingular quadratic spaces over a finite field of odd characteristic it is isometric to the standard dot form on F7^6. Every corrected 337 evaluation has square 5. By the two-extension table, residual vectors on the same line are jointly eligible, and independently directed ones fail joint eligibility precisely when their dot product is 1 or −1. This concerns existence of a maximal totally isotropic plane perpendicular to both, not simultaneous eligibility of the whole family.

**Exact finite claim.** In the standard form there are at most ten lines with square-5 representatives whose pairwise products have absolute value one (i.e. residues 1 or 6). The value ten is attained in the modular space. It follows that any eleven distinct actual 337 fields at rank 38, in particular ones sharing a positive pair, contain two jointly eligible in at least one maximal extension. The modular witness does not give a family on an actual graph.

To normalize a candidate with at least two lines, choose signs for their representatives so the pair product is 1. By Witt extension in a nonsingular symmetric bilinear space of odd characteristic, an isometry between their span and the span of v=(1,2,0,0,0,0), u=(0,4,0,0,1,3) extends to the whole space. The pair Gram is [[5,1],[1,5]], with nonzero determinant 24≡3, so the span is nondegenerate and the two labels are indeed independent. Orient every other line by its unique sign having product 1 with v. It must then have square 5 and product ±1 with u. The remaining list has 651 representatives. Test pairwise ±1 compatibility on these representatives.

The following standard-library bitset replay exhausts the resulting clique problem. At each node a greedy partition of the current candidate vertices into independent color classes gives an upper bound, and the reverse branch order excludes only vertices already branched on. Branching continues unless the bound is at most the current exact witness size. The stable order used here visits 374,107 nodes and returns eight additional vertices.

```python
#!/usr/bin/env python3
from itertools import product
from collections import Counter
v=(1,2,0,0,0,0)
u=(0,4,0,0,1,3)
def dot(a,b):return sum(x*y for x,y in zip(a,b))%7
V=[x for x in product(range(7),repeat=6) if dot(x,x)==5]
assert len(V)==16856 and dot(v,v)==dot(u,u)==5 and dot(v,u)==1
V=[x for x in V if dot(x,v)==1 and dot(x,u) in (1,6)]
assert len(V)==651
A=[sum(1<<j for j,y in enumerate(V) if dot(x,y) in (1,6)) for x in V]
assert Counter(a.bit_count() for a in A)=={182:350,196:300,0:1}
order=sorted(range(len(A)),key=lambda i:(A[i].bit_count(),i))
A=[sum(((A[i]>>j)&1)<<q for q,j in enumerate(order)) for i in order]
best=[]
nodes=0
def expand(path,P):
 global best,nodes
 nodes+=1
 if not P:
  if len(path)>len(best):best=path
  return
 Q=[];C=[];Z=P;k=0
 while Z:
  R=Z;k+=1
  while R:
   bit=R&-R;i=bit.bit_length()-1
   Q.append(i);C.append(k)
   Z^=bit
   R&=~(bit|A[i])
 for i,k in zip(reversed(Q),reversed(C)):
  if len(path)+k<=len(best):return
  expand(path+[i],P&A[i])
  P^=1<<i
expand([], (1<<len(A))-1)
witness=[v,u]+[V[order[i]] for i in best]
assert len(witness)==10
assert len(set(witness))==10 and all(dot(x,x)==5 for x in witness)
assert all(dot(x,y) in (1,6) for i,x in enumerate(witness) for y in witness[i+1:])
print('maximum',len(witness),'search nodes',nodes)
print(witness)
```

As a simple occupancy corollary, let n actual rank38 fields be in any family and graph-connect a pair if it is jointly eligible somewhere. The complement has no K11. For 11≤n≤20, Turán therefore forces at least n−10 jointly eligible pairs; these can occur in different extensions. This gives at least three witness pairs in a 13-member same-positive family and six in a 16-member one.

A clean independent replay reproduced 374,107 nodes and the ten-line modular witness.
