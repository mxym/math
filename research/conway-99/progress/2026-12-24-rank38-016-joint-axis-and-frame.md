# Genuine 016 decompositions share the 020/022/024 inventories and the two highest long-slot supplies

Zhang, Yongxian

Let a line mean the pair ± of a nonzero genuine integral field of a hypothetical SRG(99,14,1,2). Fix either orientation of a neutral axis d and write m(d) for the number of unordered decompositions d=f+h into two actual neutral norm-16 fields. Simultaneously reversing the signs is a bijection between the lists for d and −d, so m(d) is charged once per unoriented axis. N_t counts both orientations; E_t is the sum, over those orientations, of the edge count in one shore (the two shores have the same edge count). L28,L27 count only the selected unit-long 337 tickets of the established four-opposite-neighbor supply theorem, at most two per paying line. These are not all 337 pairs of those radii.

## Three capacity tables

For 020, at e=0 and 1 respectively, m≤7 and 5 (rank free). On an actual L28-paying line it is ≤6. For 022, at e=0,1,2, the combined bounds at native rank 38 are m≤6,5,1; on a paying L27 line, m≤5. For 024, m≤5 at native rank 38. Thus if T_j counts unordered pairs of different physical 016 lines with absolute ordinary product j,
```
2T6 + L28 ≤ 7N020 − 2E20,
2T5 + L27 ≤ 6N022 − E22,
2T4 ≤ 5N024.
```
In the second row a further 3 times the oriented population of e=2 lines can be subtracted. Indeed j=6,5,4 give respectively a unique lower-norm sum-line ±(f±h) of cost 20,22,24, and conversely each unordered decomposition of a chosen orientation contributes exactly one such pair.

**Cross-summands are all in the unit range.** By the ordinary 016 overlap and cube lemmas, no two different nonopposite 016s have product 7 or greater than 8, and an 016 has at most two +8 partners. Distinct decompositions of a nonzero d cannot share a summand and, in the present range, cannot share an underlying line even oppositely: every summand has positive dot d²/2 with d. If two cross-summands f,g have product 8, u=f−g is an 016, u⊥d, and f,−g,d−g are three distinct +8 partners. Hence all four cross products are at most 6. Since each pair sums to d²/2, the possibilities are 4–6, 5–6 or just 6 for d of cost 20,22,24. Each cross difference therefore has cost 20,22 or 24, and is signed unit by the short-shell theorem. Established sources: https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-24-unrestricted-slot-all-016-026-cost16-deleted.md and the preceding unconditional genuine 016 collision bound.

**Disjoint cancelled zero sites.** Each d is signed unit. Within one decomposition every common nonzero site cancels: J has size 6,5,4 respectively from f·h=(d²−32)/2. At a J-site, f and h take opposite signs. The other two summands in any different decomposition both vanish there: a nonzero value would have opposite sign to one of the first two, impossible because their cross difference is unit. Thus all J on a fixed d are disjoint. Each J induces a bipartite graph, of maximum degree 4 (inside the two independent 016 shores) and codegrees ≤2. At a member i of J the height, the number of neighbors it has on either d-shore, is 4−deg_J(i). Indeed the four opposite-sign neighbors from f split into the J-neighbors and the private support of f, while private h-neighbors have the other d sign.

For any neutral unit d with s sites per shore, write n_i for its zero heights and D≥0 for the sum of binomial own-shore degrees taken over all signed vertices. The unrestricted co-degree identities are
```
Σ_zero C(height,2) = s(s−1)−6s−9e−D,
n0 + Σ_{j≥3} C(j−1,2)n_j = s²−19s+99−5e−D.
```
See https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-24-unit-long-slot-020-022-024-actual-supply.md . Our tiny verifier enumerates **all** bipartite labelled graphs on ≤6 points with those necessary degree/codegree bounds (no assertion that all are real). The distinct height histograms for |J|=4,5,6 number 7,12,24. Each |J|=6 costs at least 4 in Σ C(height,2). At s=10 the entire board has at most 30−9e, so the integer ceilings are 7/5. On a paying L28 line the same source shows n0=6 and a single high station p, of height 4, with no height 3. This p cannot be in J: if so p is isolated in J and the other five sites must have degree ≥2, forcing K2,3, forbidden by codegree. Therefore its six units of second moment are unavailable to the J sets: at most (30−6)/4=6 decompositions.

For |J|=5, every graph costs at least 6 in the second moment and at least 1 in Σ_high C(h−1,2). Thus e=1 gives floor((44−9)/6)=5; e=2 leaves at most 11−10=1 unit in the high budget. On an actual r27 line one has e=0 and at least four blind zeros and a genuine height-four zero p. The entire high budget is ≤7. If p belongs to no J, 3 units are already gone, giving m≤4. If p belongs to one J, that J costs at least 3 and every other at least 1, giving m≤5.

**The e=0 rank-38 cap for 022.** Set u_i=2f_i−d=f_i−h_i, considered up to sign for each decomposition. Then u_i⊥d, u_i²=42, and u_i·u_j=±2 when i≠j. In the ambient nonsingular six-dimensional native reduction over F7, d²=22 is nonzero, so d⊥ is nonsingular of dimension 5. For at least two lines all their u_i are nonzero modulo 7 by the mutual products (the m≤1 case is done). They determine distinct projective lines: each self-product is 0 modulo 7 whereas every cross-product is nonzero. Fix u_1=e0; in this five-space choose isotropic f0 with e0·f0=1 by subtracting (f0²/2)e0 from an arbitrary dual. Change the signs of the other u_j to give e0·u_j=2. Each has the unique expression 2f0+y_j−(y_j²/4)e0 in the hyperbolic-plane complement, which is nonsingular ternary. Their pairwise scalar products are −(y_j−y_k)²/2, so all nonzero distances are ±4 mod 7. Over F7 either nonsingular ternary form is diagonal (1,1,1) or (1,1,3) up to isometry. The elementary finite-field classification is only needed up to a scalar: diagonalize and reduce square classes; two nonsquares may be replaced by two squares since 3 is a sum of two squares mod 7 (1²+3²=3), and a two-by-two change with determinant 3 does it. The program handles **both** determinant classes. Translate one y_j to 0. For the 98 possible other y there are 1,98,1344,3584,1260,0 cliques of sizes 0–5 by exhaustive increasing-order traversal. Thus m−2≤4, proving m≤6. For 024 the u_i have squared norm 40, nonzero modulo 7, and all distinct are mutually orthogonal since every cross product is 6. They lie in a five-space since 24 is nonzero, hence m≤5.

## Exact coupling of the three axes

For each axis consider unordered pairs of distinct decompositions. They comprise four distinct unsigned 016 lines. Write the four actual summands as d/2±x and d/2±y. Then the same quartet, on its other two partitions into unordered pairs of lines, decomposes the axes ±(x+y) and ±(x−y) respectively; for example x−y=(d/2+x)−(d/2+y)=(d/2−y)−(d/2−x). These three axes are nonzero and pairwise orthogonal. From the cross-product intervals, the three costs are either (20,20,24) or (20,22,22). The multiplicity is exactly one per partition: for four distinct real lines a nontrivial equal-sum relation with all four coefficients ±1 has unique signs up to a global reversal. Otherwise subtract/add the two relations, obtaining a signed zero-sum on a nonempty proper subset and on its nonempty complement; at least one has ≤2 different lines, impossible. Thus the above procedure is reversible without an automorphism assumption. Summing once per unoriented axis,
```
Σ_{020} C(m,2) = (1/2)Σ_{022} C(m,2) + 2Σ_{024} C(m,2).
```

## Two universal rows in the 138-coordinate interface

First, the old genuine 016 charged-root argument gives 52N016+12H2≤83160+C where C counts actual unordered pairs of oriented 016s, each charged at most once, and each with dot +6. Here H2 is the oriented two-cube shadow inventory of the original C8 deck, with H2+3H3=N016; if 018 is absent the left gains 84N014 for the reserved Fano flags, not otherwise. In an unoriented pair of lines with absolute dot 6 there are exactly two simultaneous orientations giving +6. Hence C≤2T6 and the strengthened first source row is
```
52N016+12H2+2E20+L28 ≤83160+7N020.
```
This replaces the old 9N020 upper charge, not an additional disjoint set of paid roots. Sources: https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-21-rank38-unconditional-016-collision/README.md and https://github.com/mxym/math/blob/main/research/conway-99/progress/2026-12-21-rank38-337-collision9/README.md .

Second, put a=N016/2. The real minus-four eigenspace of the SRG has dimension 44. For representatives of the a antipodal lines, the PSD matrix M=Σ ffᵀ has trace 16a and rank ≤44, hence tr M²≥256a²/44 (also valid at a=0). The exact cost-26-or-longer uniqueness theorem linked above gives T3≤G026/2, using the **raw** neutral cost-26 count including nonunits. T8≤a because each 016 has at most two partners of absolute product 8 as lines. T7=0; products larger than 8 do not occur. Group all remaining products of size ≤2 at the conservative weight 4. Then
```
tr M² ≤ 256a+8 C(a,2)+10T3+24T4+42T5+64T6+120T8.
```
Substituting the three true capacity bounds gives the unrestricted rank-38 row
```
(20/11)a²−372a+64E20+21E22+32L28+21L27
 ≤ 5G026+60N024+126N022+224N020.
```
Every tangent 20a²≥40ka−20k² is valid, so this gives an explicit family of linear rows in the chart for every chosen k; L28,L27 may be retained only in their specified actual ticket ledgers, or dropped to obtain a pure chart inequality. The second moment may be replaced by its stronger discrete three-site-class lower bound: let S(n,k)=k floor(n/k)^2+(n mod k)(2floor(n/k)+1), then tr M²≥S(16a,99)+2S(32a,693)+2S(24a,4158), since the sums of entries respectively on the diagonal, unordered edges and unordered nonedges are 16a,−32a,24a. The trace claim also follows by ∑_{xy}M_xy²=tr M². The two source inequalities are **simultaneous necessary inequalities** on the same variables; do not add both L28 margins as if they represented distinct stocks. E20=693·344 atom468, E22=693·344 atom471; N022 is actual signed unit (not N222), and G026 is raw (equal to N026+8G121). These constraints do not prove a rank or Conway graph exclusion. The new first row and moments give a further numerical sharpening on the missing-018 face, but no floating result is asserted as a theorem here.

```python
"""Independent finite checks for the true 016 decomposition prices; standard library."""
from itertools import product,combinations
from math import comb
def heightwords(k):
 out=set()
 for a in range(k//2+1):
  pairs=list(product(range(a),range(a,k)))
  for mask in range(1<<len(pairs)):
   N=[set()for _ in range(k)]
   for i,(p,q) in enumerate(pairs):
    if (mask>>i)&1:N[p].add(q);N[q].add(p)
   if any(len(u)>4 for u in N)or any(len(N[i]&N[j])>2 for i,j in combinations(range(k),2)):continue
   h=[4-len(v)for v in N];out.add(tuple(h.count(i)for i in range(5)))
 return out
P=lambda h:sum(comb(i,2)*v for i,v in enumerate(h))
H=lambda h:h[3]+3*h[4]
for k,size,p,h0 in [(4,7,4,0),(5,12,6,1),(6,24,4,0)]:
 hs=heightwords(k)
 assert len(hs)==size and min(map(P,hs))==p and min(map(H,hs))==h0
 if k==6:assert all(not h[4] and h[2]>=4 for h in hs if h[3]==0 and h[4]<=1)
 print('PASS',k,'cancelled sites:',size,'height words; minimum second budget',p,'high budget',h0)
for disc in [1,3]:
 def dist(x,y):return ((x[0]-y[0])**2+(x[1]-y[1])**2+disc*(x[2]-y[2])**2)%7
 Y=[x for x in product(range(7),repeat=3)if dist(x,(0,0,0))in (3,4)]
 assert len(Y)==98
 V=[sum(1<<j for j,y in enumerate(Y)if dist(x,y)in (3,4))for x in Y]
 hist=[0]*6
 def cliques(avail,k):
  assert k<=5;hist[k]+=1
  while avail:
   bit=avail&-avail;avail-=bit
   cliques(avail&V[bit.bit_length()-1],k+1)
 cliques((1<<98)-1,0);assert hist==[1,98,1344,3584,1260,0]
 print('PASS F7 norm form third coefficient',disc,':',hist,'including all possible literal cliques; m22<=6')
print('PASS all discrete inputs; the graph counting implications and co-occupancy restrictions are proved in the manuscript.')

```
