# Cost-21 directions at different edges of one triangle: absolute angle at most four

Zhang, Yongxian.

For an SRG(99,14,1,2) let d_i=(3I−A)e_i and, at a positive edge pq of a charge-one cost-21 field u, write z=u−(d_p+d_q)/2. "Angle" below is the absolute Euclidean scalar product of centered directions, not a trigonometric angle. Normalize the two directions z at pq and w at pr in one triangle pqr so d=z·w≥0.

**Result.** One always has d≤4. No 7-rank hypothesis or missing short shell is assumed. Additionally d=4 entails the existence of a unit charge-one cost-25 field, and d=3 entails a unit charge-one cost-27 field. If both unit types 125 and 127 vanish, as on the selected rank-38 face contained in {018,024,121}, then d≤2. This does not exclude that face, let alone the graph.

The previous [angle-six hand proof](https://github.com/mxym/math/commit/2cf54b6f6f029063428c95da2ecc7c2c12dcb660) gives d≤5, describes the cost-21 six-cycles, and verifies the integer field
```
c = (d_q+d_r)/2 + z−w,     ||c||²=33−2d.
```
At q,r,p its coordinates are respectively 1,1,−1. We write X,Y,R for the three 12-point exclusive wings of p,q,r. Their internal edges are perfect matchings; each pair of wings is joined by a perfect matching. The 60 remaining sites are called dark. Each dark site has two neighbors in each wing. The two parents in X uniquely identify it; a nonmate pair in X has p and precisely one dark site as common neighbors. Thus the six dark sites of a marked direction incident at p are determined by pairing each of the two six-element X sign classes into three matching edges. On X the centered signs are ±1/2, opposite across a mate pair; the other active wing has opposite signs under its matching to X, and the remaining wing carries 0. The signed dark triples induce a six-cycle, K₃,₃ minus a matching.

**Why d≥3 produces a unit field.** Let k be the number of differing choices among the six X-mate-pair signs, and let h₊,h₋ count common marked dark sites with equal and with opposite signs. Then d=3−k+h₊−h₋. If i is a common dark site of opposite sign, its two X-parents belong to the same disagreement quadrant, so k≥2. Each sign class of *equal*-sign common dark sites has size at most one: for j in that class, i and j are nonadjacent in the same-sign triple of one six-cycle, but in opposite triples of the other, where i has only one nonneighbor. Thus h₊≤2 and d≤2. At d≥3 all common dark entries cancel in z−w. The entries of c at the triangle, on the three wings, and on unshared dark sites are visibly 0 or ±1. In particular if d=5 then c is unit of cost 23, with 6 positive and 17 negative sites. The two smaller conditional statements follow as well.

**Available edges on c.** Write P,N for its signs, e_P,e_N for their respective internal edge counts. From (A+4I)c=−2·1, each positive has 6 more negative than positive neighbors, while each negative has 2 more positive than negative neighbors. Hence e_N=e_P+1. The total common-neighbor budgets over unordered pairs of P sum to 30−e_P. The contribution from N alone is
```
Σ_{i∈N} binom(2+deg_N(i),2)
  =17+4e_N+Σ_{i∈N} binom(deg_N(i),2) ≥ 21+4e_P.
```
Thus 5e_P≤9. The actual edge qr makes e_P=1 and e_N=2. No arbitrary rule about the sign graph of other norm-23 fields is used.

## Complete finite angle-five classification

Fix p and the ordered edges pq,pr. Its remaining twelve neighbors X form six unordered mate pairs. Independently relabel the two members of each mate pair so the initial z has the standard sign pattern. Its six dark X-pairs are two perfect matchings of six axes, one per sign. Under S₆, the ordered pair of matchings has three types: their common edges number 0,1 or 3 (equivalently, the alternating union has cycles of lengths 6, 4+2, or 2+2+2). For w on the second edge there are exactly 32 sign patterns up to negation, times 15² pairs of matchings. The standard-library replay generates all of these as actual 99-coordinate vectors f=2z and tests |f·g|=20. Each first type yields 84 possibilities, for 252 total. Acting by explicit signed-axis permutations fixing z up to sign and fixing p,q,r gives 4, 11 and 10 orbits respectively, altogether 25 (the multiplicities and IDs are in the manifest; separate representatives need not be distinct under a larger symmetry). No automorphism of the unknown graph is asserted; these are renamings of the local construction.

For each representative take the induced graph on the triangle, all three wings, and the dark support of either marking. The two dark supports meet in two or three sites, so the total order is 49 or 48. Adjacency to p and its 14 neighbors is fully known from the true two-parent labels. Other unordered pair variables in this subgraph are free except for the following necessary facts:
1. Within each of the two other wings and across them, each wing site has one neighbor in the stipulated wing. Every selected dark site has two neighbors in each wing.
2. All support sites of the two original cost-21 fields, their reflections and the cost-23 field c are included. For each of these five vectors and every included site i, the equation Σ_{j∈P} B_ij − Σ_{j∈N} B_ij = −2−4u_i is therefore exact. The central positive/negative edge counts are (1,0) for cost 21 and (1,2) for c.
3. Each original six-cycle is induced as above. Every site of its non-X active wing sees exactly one of its six signed dark sites.
4. For each pair i≠j in the induced graph, (B²)_ij+B_ij≤2. For any pair involving p,q or r there is equality, because its endpoint's full neighborhood is already present. No budget involving an unrepresented site is assumed exhausted.

Boolean conjunctions encode two-step paths, and a truncated unary counter encodes lower and upper bounds on literal counts. Both are encoded in both directions. Every genuine extension would thus give a satisfying assignment of this finite formula. Each of the 25 formulas instead has the empty clause derived by the supplied positive-hint reverse-unit-propagation proof. Preprocessing is not trusted as a decision oracle. The verifier checks every input SHA before replay, every derived clause by actual unit propagation, and the final empty clause. The certificate reports no graph satisfying even the local necessary constraints; no graph-search completeness beyond those constraints is required.

## Reproduction

Extract the [self-contained replay](rankfree-cost21-triangle-angle-five-replay.tar.gz) (SHA-256 `e950b780aae89fd55eeaa9550a1d7e581982368d114fbdb8b7a9327882120ec1`) and enter `angle5/`. Then run `python3 replay.py` (Python standard library only), or e.g. `python3 replay.py 0 3` to verify two named representatives. The three normal forms, all 252 physical angle-five inputs, all 25 orbit partitions, every DIMACS instance and every contradiction are regenerated and checked. No network, SAT solver, or floating-point library is needed. The discovery run used CaDiCaL 2.1.3 with plain LRAT; unused derivations were removed by dependency tracing. Original scalar-product normalizations use the unscaled centers; the input vectors in the verifier are twice those centers, of squared norm 48.
