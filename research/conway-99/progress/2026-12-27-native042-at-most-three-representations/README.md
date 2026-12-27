# A native 042 line has at most three physical anticomplete-triangle representations

Zhang, Yongxian · 2026-12-27

**Prior result and scope.** The at-most-three representation threshold was already proved in [the eight-fiber cube exclusion](../../rook-array-exclusion/cube-eight-fibers.md). This package supplies an independent alternative exact checker, with a different exhaustive star-domain method and the same 160 contact systems. It is not a claim of a new threshold or first proof.

In any hypothetical strongly regular graph with parameters (99,14,1,2), put (D=3I-A), (E_T=D1_T+1/3) for a physical triangle T (the constant vector is implicit). A structural unoriented 042 axis is a line ±h from an anticomplete triangle pair; orient it once and count the distinct ordered pairs with h=E_A−E_B. **Every such line has at most three representations.** No rank, Fano, signed-palette, triangle-free 337, grid-root, or automorphism assumption is imposed. This is not a proof that the graph does not exist.

Let H_i count lines with exactly i physical representations, Π the total number of prisms, and p_g the number of physical prisms with a given native 339 prism image. The [host-only transfer identities](../2026-12-25-rank38-anticomplete-triangle-axis-graph/) therefore give
```
 H1+2H2+3H3=3696−Π,     H2+3H3=2 Σ_g binom(p_g,2),
 H1+H2+H3 ≥ ceil((3696−Π)/3) ≥ 770,
 Σ_g p_g² = 3696−H1−H2 ≤ 3696.
```
Here Σ p_g=Π≤1386. The bounds above concern actual prism/triangle fields, not every codeword of the indicated norm, and not every 337 receipt. The earlier [no-common-grid-root result](../2026-12-27-042-four-no-common-grid-root/) is used as a proved input, not as the conclusion for the unrooted case.

## The complete 24-site input and 75 outside words

The host-only transfer theorem already gives k≤4. Suppose k=4. Name the positive and negative triangles A_i,B_i, i=1,...,4. Each family is pairwise anticomplete; A_i and B_i are anticomplete; every A_i and B_j, i≠j, meet by a perfect matching of their three sites. All eight fibers are disjoint. Their 24-site adjacency K is 5-regular. Normalize seven matches on a spanning tree of the eight-fiber crown by transporting point labels. The other five freely range over S3, giving 6^5=7,776 ordered charts. We identify only index permutations (S4), simultaneous sign-side exchange, and labels of the base triple (S3). After relabeling we restore the tree normalization. All charts fall into 79 orbits, without assuming a host automorphism.

The zeros of h fall in sets X_i when they see A_i, equivalently B_i. Each |X_i|=18; each distinct pair intersection has size 3, the shared rung-cap triple of prisms A_i B_j and A_j B_i. No vertex belongs to three X's. These facts and the 21+21 signed sites were proved in the same earlier host-only theorem. Thus the complete outside domain is:
* 9 residual positive and 9 residual negative sites. Each sees one site in each of the four opposite-sign triangles and no like-sign triangle.
* 9 singles per i, seeing one site in each of A_i,B_i only.
* 3 double sites per unordered ij, seeing one site in each of A_i,B_i,A_j,B_j only.
* 3 empty sites touching none of the 24.

The six double triples are each independent. For each ij the two distinct prisms share one 339 image, so a single edge on the positive triple is impossible by the [single-positive-edge prism inverse](../2026-12-22-native-C339-prism-fibers.md). The same theorem excludes exactly two positive edges by the nine-site density gap. A triangle would be a common root of two grids on the k=4 line, excluded by the earlier no-common-grid-root theorem. The three empty sites are **not** assumed independent or adjacent. No assumption is made on any other exterior edge.

Let W be the 75×24 matrix of exterior 0/1 attachment words. Exactly one contact is chosen in each named triangle in its type. All multiplicities are allowed until excluded by necessary equations. From the SRG identity,
```
 WᵀW = 12I+2J−K−K²,       WK ≤ 2J−W.
```
Two distinct outside sites share at most two named neighbors. The verifier enumerates all nonnegative integer multiplicities, enforcing the type totals and these constraints. It branches exhaustively on a single multiplicity within its residual interval; the choice of branching order is heuristic only. All 79 charts together require 3,745 search nodes in the reference run. Exactly the following 10 charts and 160 multisets survive. Relabeling each multiset by the stabilizer of its core gives 26 actual input orbits.

| Normalized crown | 111 | 130 | 304 | 1384 | 1623 | 1636 | 1642 | 4054 | 4059 | 4647 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Word multisets | 4 | 39 | 2 | 4 | 4 | 4 | 2 | 42 | 50 | 9 |
| Physical input orbits | 1 | 10 | 1 | 2 | 1 | 2 | 1 | 3 | 3 | 2 |

## Exhaustive two-layer star obstruction

All reasoning below is on actual 0/1 neighbor sets. No linear-program infeasibility, probabilistic conclusion, approximate spectral threshold or solver status is used.

1. Known entries of A are initialized from K,W and the six independent triples. Maintain symmetric binary lower and upper bounds L,H. Every entry in A²+A equals the corresponding entry of 12I+2J. If its known lower count is too big, or its upper count too small, reject. If a lower count is saturated, an unused edge term or potential new common neighbor cannot be added. If the upper count equals the target, every potential term supplying it must occur. Iterate, treating the diagonal degree equation on the same footing. Seven of the 26 table orbits are already impossible.

2. For each remaining table fix one of its actual double sites i. Its four named neighbors are two disjoint pairs, the two rungs on which it is the cap. Every neighborhood is a seven-edge matching, so its remaining ten neighbors S are exterior, have no neighbor in those four, and induce a perfect matching. Enumerate every possible S. In general for an exterior vertex j with named word w and f=|w|, its exterior neighbors' words sum entrywise to 2−w−Kw, and their number is 14−f. Outside words have weight 0, 2 or 4. If c empty neighbors are selected, then the numbers of weight-two and weight-four neighbors must be 4+f−2c and 10−2f+c; this uses that K has degree five. At an empty center c ranges from 0 to 2 among the *other* two empty sites. Two choices for the same neighborhood may not share two named sites, since they already share the exterior center. A double site cannot select another member of its own triple. Exact-cover branching takes every allowable subset on a pivot row with its exact remaining quota. It does not require specific function of the labels or any particular order among resulting stars.

3. We use one canonical choice of c empty labels at i, equivalent under their permutations. The 19 retained inputs give 1,412 such first-star sets, or 171 orbits after permutations of equal words and core-table stabilizers fixing i. In contrast, for every second-layer vertex the program expands **all** choices of empty labels; no independent canonical choices are made on interacting stars. Upper limits inside the finite catalog exceed 2^75, the size of the unrestricted powerset. Try the interval check from step 1 again with i's star fixed.

4. For fixed S enumerate complete exterior stars D_j of all j∈S, keeping named words attached. Their centers must visit i, have exactly one neighbor in S, and cannot touch any outside site already using both its possible common neighbors with i among the named vertices. For distinct j,k∈S the retained pair must obey both symmetry of their mutual edge and
```
 |D_j ∩ D_k| = 2 − W_j·W_k − 1_{k∈D_j}.
```
Repeatedly discard possibilities having no compatible partner in one of the other nine lists. If these exact pair tests are inconclusive, search the remaining finite lists. For every exterior z, the number of the ten stars containing z must equal 10 at i, 1 in S, and 2−W_i·W_z at any other z. The last equation uses that i and z are nonadjacent there. Lower/upper column saturation prunes only impossible choices; whenever a choice remains ambiguous, the checker branches on every remaining star in one list. An actual graph would supply ten choices obeying all these requirements, so proving no such choice suffices; this test need not be sufficient for completing the rest of the graph. **All 171 first-star orbits fail.** This excludes unrooted k=4, finishing the theorem.

## Reproduction

With Python 3 and NumPy, run `OPENBLAS_NUM_THREADS=1 python -IB verify.py`. The sole non-stdlib dependency is used for small integer arrays. No external files, network, SAT/LP package or floating feasibility tolerances are needed. Python's integer bitsets store independent complete neighbor words. The only floating calculation is a branch-order score in the integer multiset search; it is never used to reject any value.

Independent shards (cover all 10 nonempty charts once):
```sh
python -IB verify.py scan
python -IB verify.py 111 130 304
python -IB verify.py 1384 1623 1636 1642
python -IB verify.py 4054 4059
python -IB verify.py 4647
```
