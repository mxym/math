# At least 22 line-disjoint intermediate-high square pairs in the last rank38 palette

Let N≥5922 denote all actual unoriented 020 lines in the final exactly-seven selected-family palette 016,020,121,125,127,226,337 at rank 38 (no018,026,024,228,230). A high pair means an actual pair supporting the same induced square, with aligned real product >6. The only possible high products are 7,9,10,12,13: absolute products ≥14 other than equality give a nonzero neutral field of cost<14; products 11 and 8 would give a neutral cost18/24 field necessarily unit (a double translates to charge1 cost ≤19), contrary to the absent types. We show there are at least 22 pairwise line-disjoint high pairs of product *strictly less than 13*. No minimum-field assumption. We do not exclude the whole palette, and the pairs need not use distinct squares.

Use c2ccc9017a36aa2625431b31277dd3112e01c228: a subfamily without any high pair has size n satisfying 1080(n−5922)+3486G014≤−92448; here G014 counts directed physical Fano fields, 0,2,4. Write d=G014/2 for the number of actual Fano directions and define a wider subfamily S by requiring only that there be no intermediate-high pair (products 7,9,10,12) inside S. Thus every high edge internal to S has aligned product 13. We will cover all of those edges with at most 28d members of S, not by a global absolute-angle-13 bound for arbitrary fields.

**Normalization and 28 physical bins.** For each unoriented Fano line choose and fix one orientation w; its positive and negative seven-sets X,Y form the bipartite complement of the Fano plane. At product13 the two true020 fields have difference of norm14, namely ±w, no opposite signs and thirteen common signed sites. The previously established uniform 13-overlap geometry (first step, not the later enumeration restricted to minima, of research/conway-99/progress/2026-12-22-min020-angle13-and-Y24-prism-stock.md) gives common sign shore sizes six and seven, with the larger shore all height-one at w, and the smaller shore three blind and three height-one. Orient both fields by making the smaller side positive; order them uniquely as f−g=w (switch endpoints if necessary). Then f has exclusive positives Xr⊂X of size four, exclusive negatives Yn⊂Y of size three; g has exclusive positives Yr⊂Y of size four, exclusive negatives Xn⊂X size three. The parent geometry gives e(Xr,Yr)=7, so there are exactly 28 ordered choices of (Xr,Yr) for this fixed orientation of w. Both fixed private blocks, Xr×Yn in f and Xn×Yr in g, contain a square (indeed K4,3 minus three disjoint edges, or verify the two C4 counts for all 28 splits in the companion checker). Every pair is assigned to exactly one bin: the choice of relative alignments does not depend on which counted square is used since the aligned product is nonzero of fixed sign, and the role of the six signed common sites fixes simultaneous reversal.

**Every bin contains at most one physical pair.** Suppose distinct unordered pairs (f1,g1),(f2,g2) have the same bin (w,Xr,Yr). They are four different lines: a chosen f determines g=f−w, and f cannot equal ±g of the other pair by their values on the Fano support (the two private f/g choices are disjoint). f1,f2 agree on their seven private Fano entries, and have no opposite-signed entries elsewhere. Indeed a common positive in a normalized pair is either a blind or sees only parents in Xn,Yn; a common negative sees parents in Xr,Yr, never a blind. These three physical position classes are disjoint and determined by the split. Thus f1·f2≥7, and both contain the fixed Xr×Yn square in the same orientation. In S the product must be 13. The two g's likewise share their fixed square, and satisfy g1·g2=f1·f2 since f_i·w=7. Their differences f1−f2=g1−g2 equal another oriented Fano direction w′. It is disjoint from w since f1,f2 agree on supp(w). The public all-rank theorem research/conway-99/progress/2026-12-20-norm14-all-intersect-orthogonal-ten.md proves that any two different Fano supports intersect (orthogonal lines actually meet in four physical sites). Thus this second occupant is impossible. With at most one edge per bin, the at most 28d high edges in S have a vertex cover of size at most 28d. The bound d≤2 follows directly from research/conway-99/unpublished-neighbor-sieve/shared-norm-18/original-site-fano-four.md: missing 024 rules out real Fano angles 1 and 2, missing 230 rules out 4, and three pairwise orthogonal Fanos do not coexist. Both sources are present at c2ccc9017a36aa2625431b31277dd3112e01c228.

Delete this cover from S and apply the previously established no-high independence bound. If all the intermediate edges in the whole graph are covered by removing c lines, its remaining family qualifies as S; hence c≥N−floor((1080*5922−92448−3486G014)/1080)−14G014. At N=5922 and G014=0,2,4 the resulting minima are 86,65,43. The endpoint set of any maximal matching is a vertex cover, so at least 22 line-disjoint intermediate-high pairs exist in every case. This use of a conditional vertex cover should not be confused with the separate 140 absolute-product-13 bound only when at least one endpoint is minimal.

```python
from itertools import combinations
X=range(7);A=[set(range(7))-{i,(i+1)%7,(i+3)%7}for i in X]
C=lambda a,b:sum(v in A[u] for u in a for v in b)
def n4(a,b):return sum(len((A[u]&A[v])&b)*(len((A[u]&A[v])&b)-1)//2 for u,v in combinations(a,2))
a=set(X);hits=[]
for xx in combinations(range(7),4):
 x=set(xx)
 for yy in combinations(range(7),4):
  y=set(yy)
  if C(x,y)!=7:continue
  hits.append((n4(x,a-y),n4(a-x,y)))
assert len(hits)==28 and min(min(x) for x in hits)>=1
for g in (0,2,4):
 alpha=(int((1080*5922-92448-3486*g)//1080))
 eta=5922-alpha-14*g
 print('G014',g,'alpha≤',alpha,'non13-cover≥',eta,'non13-matching≥',(eta+1)//2)
assert min(5922-(1080*5922-92448-3486*g)//1080-14*g for g in (0,2,4))==43

```


Independent standard-library replay passed: all 28 oriented physical splits have a square in each private block; for G014=0,2,4 the calculated independent bounds are 5836/5829/5823, vertex cover lower bounds for intermediate-high edges 86/65/43, and matching lower bounds 43/33/22. The cited rank-free Fano intersection and global at-most-two-orthogonal-Fanos implications were checked against their published statements. This does not rely on the minimum-endpoint 140 estimate.
