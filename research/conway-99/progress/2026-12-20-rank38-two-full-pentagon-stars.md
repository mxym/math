# Two complete 39-site prefix obstructions at mod-7 rank 38

Zhang, Yongxian · 2026-12-20

This strengthens the [three-footprint exclusions](2026-12-20-rank38-two-clean-pentagon-prefixes.md) for the same two prefixes.

**Scope.** In either of the two labelled induced 39-point graphs `CH[1]` or `CH[2]` in the sibling script, it is impossible to complete the last two pivot stars of the underlying clean pentagon inside a Conway graph of Seidel 7-rank 38. No further contact word, third-site footprint, internal matching or eigenspace symmetry is prescribed. This is **not** exclusion of all BB or all BD pentagons. The input charts are consistent local candidates, not induced configurations known to occur in a Conway graph. It is also not asserted that they extend to a 99-point graph if the rank bound is removed.

## Input

Number the underlying chordless pentagon by 0..4 cyclically. The ten two-contact points Q are 5..14 in lexicographic order of their two labels. There is a single Q edge 5--12 in case 1 (BB, 01--23) or 5--13 in case 2 (BD, 01--24). The eight points seeing only cycle vertex i form E_i. Attach E_0,E_1,E_2 in that order at labels 15..38; their full adjacency and all Q/Core adjacencies, not just their degrees, are specified by the 39 adjacency row masks in the script. Each of 0,1,2 has all 14 neighbors present. For each of the five pivots the only missing neighbors after the Q and other cycle points are its eight E_i. The two sets E_3,E_4 are therefore disjoint prescribed *types* of size eight, with unknown labels and contacts.

Write H for the adjacency matrix of the input. In a Conway graph with adjacency A,
$
A^2=12I-A+2J.
$
The outstanding old-pair obligations are the integral matrix K=12I+2J-H-H². Its off-diagonal entries are remaining numbers of common neighbors and its diagonal entries remaining degrees.

## Exhaustive catalogue of individual contacts

Choose the group i=3,4. The unknown station x is adjacent to i, to no other cycle point, and to an arbitrary subset of the ten Q points. Try **all 1024** such Q masks for each group. The pair (x,j) with each closed pivot j=0,1,2 requires exactly 2−v_j−|(old neighbors of j in the core of 15) intersect the tentative contacts| further contacts among its eight E_j. Try all subsets of each required size. Reject any old pair that would exceed its SRG number of common neighbors, and any old-point/x pair already exceeding that bound. These are ordinary integer tests on the single new binary row v.

The matrices 27I−9A+J and 44I+11A−2J are positive semidefinite, from the real eigenspaces −4 and 3 respectively. For each principal restriction G to H, the submatrix on positions 3..38 is strictly positive definite (exact Bareiss leading minors); its inverse verifies all three omitted columns are in the span. The new column w=unit·1 + scale·v must lie in that same span, and its rational Schur complement at the new diagonal must be nonnegative. Every single-row test in the script uses exact integers (the rational inverse is represented by a numerator and positive denominator).

Write M=3I−H+4J over F7. It is 3 times the usual Seidel matrix I+2H−J. The associated global 38-dimensional marking space is nondegenerate of square discriminant (see the [rank-38 determinant argument](2026-12-20-rank38-fano-stars/README.md#setup); this fact does not assume Fano). Both displayed old matrices have rank 36, with a nonsingular square-discriminant principal pivot block M_PP. The 36 pivot marks span a nondegenerate space. Every old nonpivot mark minus its determined component lies in the anisotropic binary complement: it has norm zero (because the old Gram rank is 36), so it vanishes. Thus the entire old span is exactly that of the pivots. Independently, the three closed-star coefficient vectors (4I+A)e_i for i=0,1,2 are linearly independent actual global marking relations: (3I−A+4J)(4I+A)=70J=0 mod 7. This latter reason would also work for a split complement. In particular the new row v must pair as U=(4−v)_P with the pivots; the script also directly verifies consistency of the induced pairings with all the other old points. Let T=M_PP^{-1}. The square discriminant binary complement is isometric over F7 to diag(1,1). The global marking has zero diagonal. All the residual vectors p=(a,b) over F7 obeying a²+b²=−UTUᵀ are independently enumerated. The exhausted table is:

| old chart | physical E3 | physical E4 | total lifted stations |
|---|---:|---:|---:|
| BB | 1189 | 1092 | 15882 |
| BD | 1224 | 1368 | 18076 |

For two proposed lifts x,y, the putative edge is forced:
$
 e(x,y)=4-U_xTU_y^t-p_x\cdot p_y\quad(\bmod 7).
$
Only the representatives 0 and 1 are admissible. Additionally the script rejects two lifts if their old common-neighbor count plus e exceeds 2; if they cover the same old pair whose remaining demand is only one; or if e=1 and the new common neighbor would exceed a saturated old-site/new-site pair. These are necessary pair checks. It does **not** count a failure of an approximate spectral bound, nor does it claim the selected filters alone are sufficient to define a graph.

## Require the two whole stars, without fixing mate permutations

For each h=3,4 and every old site j, exactly K[h,j] of the chosen E_h row masks must contain j. This includes 8 when j=h. For any chosen new row x, exactly
$
2-v_h-(Hv)_h
$
of its neighbors must be among the selected E_h, since those and only those are the still-unseen neighbors of h. The possible pairwise edges are those computed above, not arbitrary choices.

In particular for x in E_h this last number is 1 minus the count of its already determined common neighbors with h. Each diagonal Q cap containing h is also itself an old j processed by the K[h,j] equations. Thus the necessary pairing between the D-caps, E_h vertices, and the internal E_h matching is enforced by the old and new equations jointly; no choice of D mates is made in advance. Other graph requirements may be left out: an empty relaxation still proves impossibility.

At each step choose an outstanding quota with fewest still-possible lifts. If fewer lifts remain than its count, return. Otherwise branch on the next contributor, intersect with all previous compatible lists, and forbid further contributors to any quota just exhausted. If a quota required several contributors, later branches may discard earlier alternatives by ordinary set-order symmetry. At the root only, a fixed physical row's nonzero residual vectors of a fixed norm are equivalent under the common orthogonal group of the anisotropic plane (multiply by their norm-one ratio in F49); zero gives only one choice. This reduction never mixes two different physical stations. Fixed labels in H are untouched.

With the scripted deterministic order the visited nodes at depths 0..4 are:

| chart | 0 | 1 | 2 | 3 | 4 | 5 through 16 |
|---|---:|---:|---:|---:|---:|---:|
| BB | 1 | 79 | 5760 | 43816 | 5108 | 0 |
| BD | 1 | 88 | 8049 | 86330 | 25585 | 0 |

No time or node cutoff is used. This says a *completion* cannot follow the required branch order past four stations; it does not say every arbitrary five-station partial configuration fails.

## Replay

Run `OPENBLAS_NUM_THREADS=1 python3 2026-12-20-rank38-two-full-pentagon-stars.py` on a platform with Python 3.10+, NumPy and SciPy (only CSR multiplication is used from SciPy). The two integer input mask lists are the complete inputs. Exact rational/finite-field arithmetic is used throughout. The `POS` lines additionally check selected shallow labelled controls directly with principal minors, the closed-star identities, and finite-field rank; they do not prune the exhaustion. Neither an SDP solver nor an external data file is used.
Independently checked shallow controls: the BB old-row masks 2147484208, 4362078288, 9261293584 and BD masks 33555024, 67108968, 8623752456, with all three mutual edges absent, each form a 42-site input passing the ordinary pair bounds, both *joint* real PSD tests and direct mod-7 rank 38. These are partial controls, not 99-vertex examples.
