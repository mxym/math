# A near-saturated 020 square fiber needs nonunit raw028 differences

This is an actual graph-field constraint, not an exclusion of the last palette. Assume the independent-shores 020 setting (no228) and a physical induced alternating square with points 0,1,2,3 carrying +,−,+,−. Choose an extra private neighbor 4 of corner 0 and consider nine genuine unoriented 020 lines through this square whose common orientation makes site 4 negative. The induced graph on these five sites has exactly the square and edge 0−4, by the matched neighborhood of corner 0 and the already exhausted two common neighbors of 0,2. Suppose all 36 products at this single bag are at most 6. Let d_ij=6−f_i·f_j, D=sum d_ij. Sum T=Σ f_i. Then ||T||²=612−2D and D≤4 by the previous square45 five-site functional applied at m9 (the same F, RHS for the external squared sum =199, total 604).

For every vertex z let a_z,b_z count the fields taking +1,−1 at z. Then O=Σ a_z b_z is the total number of opposite-sign stations over the 36 unordered pairs (no factor of two). The 23-coordinate integer dual in the checker below proves O+||T||²≥621. The five fixed stations contribute 405 to this left side and none to O. At the remaining 94, the selected neighbor mask, a,b provide all 133 locally possible columns, a superset of actual outside stations. The RHS fixes outside count, ± site counts, incidences and opposite-sign incidence sums from the equation Af_i=−4f_i, and the ten residual physical common-neighbor counts. Nonnegative linear combination is *not* assumed for equalities: each column value minus its equality projection is a nonnegative integer. Therefore O−2D≥9.

How many opposite sites can a pair with d>0 absorb? Its actual neutral difference w has entries ≤2 in magnitude, norm 28+2d, and opposite sites are precisely its ±2 entries. If d=1, any two same-signed doubles on a site set X give, after sign orientation, w−D_X of absolute charge2 and norm (30+50−14e−56)=24−14e, where e∈{0,1}; norm24 at charge2 is universally excluded (the one-positive 224 shell, see unpublished-neighbor-sieve/affine-witness.md), and norm10 is below 22. For d=2 or 3, three doubles of one sign similarly yield abs charge3 at norm 28+2d+81−84−14e≤31<33. For d=4, nine ±2 in a neutral norm36 field would exhaust its mass, but an odd number of signed doubles cannot sum to zero. Thus at most 2d opposite sites accrue to each positive-deficit pair. For d=0 two same-sign doubles on a nonedge cost22 after subtracting D_X and result in −1 at the two double sites, impossible for the necessarily 0/+1 charge−2 field; on an edge norm8 is impossible. Consequently at least **nine opposite occurrences, on at least five distinct exact-product-6 pairs**, occur in every such bag. Each of those gives a nonunit *physical* neutral norm28 difference line, not a genuine unit 028 field.

Actual difference uniqueness is even valid for the entire fixed low-angle square: on each corner the other two square vertices use two out of its four opposite-shore carrier neighbors; the remaining two are in its ten-site private wing, disjoint across four corners. The four edge caps are zero (adjacent to opposite signs); thus any shared square pair agrees on four sites, and can have opposite values only among the eight carrier sites outside these four wings and the square itself. Its dot is at least −4. If f−g=h−j up to sign after orienting/replacing the pair order, genuine equality with a common endpoint would give two endpoints equal, or a midpoint on their fixed norm sphere (impossible unless equal). For four distinct endpoints, f·h=f·j+(20−f·g)≥−4+14=10, since (h−j)·f=(f−g)·f. This contradicts f·h≤6. In the single nine bag itself one can simply use d_ij≤4 to get f·j≥2. Therefore these at-least-five are five distinct unoriented nonunit raw028 difference lines. Counting across two distinct squares needs a separate reuse argument.

```python
from itertools import combinations



def probe(m,ctype=0):
 root=[1,-1,1,-1,-1];n=len(root);E=[(0,1),(1,2),(2,3),(0,3),(0,4)];A=[set()for _ in root]
 for i,j in E:A[i].add(j);A[j].add(i)
 ps=list(combinations(range(n),2));left=[2-(j in A[i])-len(A[i]&A[j])for i,j in ps]
 C=[];vals=[];op=[];both=[];R=[99-n,10*m-root.count(1)*m,10*m-root.count(-1)*m]+[14-len(a)for a in A]+[m*(4-(len(a)))for a in A]+left
 for mask in range(1<<n):
  sites={i for i in range(n)if mask>>i&1}
  if any(w==0 and i in sites and j in sites for w,(i,j)in zip(left,ps)) or any(len(sites&a)>2-(i in sites)for i,a in enumerate(A)):continue
  for p in range(m+1):
   for t in range(m+1-p):
    if any((root[i]>0 and p) or (root[i]<0 and t)for i in sites):continue
    C.append([1,p,t]+[int(i in sites)for i in range(n)]+[((p if root[i]<0 else t) if i in sites else 0)for i in range(n)]+[int(i in sites and j in sites)for i,j in ps]);vals.append((p-t)**2);op.append(p*t);both.append(min(p,t))
 ub=[vals];bu=[20*m+6*m*(m-1)-n*m*m]
 d=(0,0,1,-2,-2,-6,-2,-6,2,3,4,3,5,4,0,4,8,8,0,-8,8,12,-8)
 dot=lambda a,b:sum(x*y for x,y in zip(a,b))
 assert len(C)==133 and len(d)==len(R)==23
 assert min(o+v-dot(d,c) for o,v,c in zip(op,vals,C))==0 and dot(d,R)==216
 print(len(C),dot(d,R))
probe(9)
```


The norm lower 604 uses the same 22-term functional in the [published square45.py](https://github.com/mxym/math/blob/af31e6d8409c93737e570b433ad6d458c104b6e8/research/conway-99/progress/2026-12-22-low-angle-square45-and-opposite-double-stock516.md), with m=9. Independent exact enumeration: 97 signed-sum columns, minimum slack 0, RHS 199, final norm lower 604. For the new signed product functional: 133 columns, minimum slack 0, RHS 216, total 621. The all-rank absence of raw224 follows from [the eliminating-small-profiles proof](https://github.com/mxym/math/blob/606ee9750fdce3327af73cb5ef1ec29fd2733274/research/conway-99/unpublished-neighbor-sieve/affine-witness.md#eliminating-two-small-profiles). No whole-square or cross-square exclusion is claimed.
