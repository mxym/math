# An entire 8×8 glue in the fixed BD pentagon prefix is excluded at rank 38

Zhang, Yongxian · 2026-12-20

**Local exclusion.** In the specified 39-point partially assigned input, the entire E0–E1 incidence block is left arbitrary. No filling of that block extends to a 99-graph with mod-7 Seidel rank 38. The rest of this 39-point transverse input is fixed. This does not exclude the BD pentagon type as a whole, or rank 38 globally.

Define the old 39-site input as CH[2] in the [two-prefix theorem](2026-12-20-rank38-two-full-pentagon-stars.md), but forget every edge between E0 and E1. Each of these eight by eight entries is now free. Only six rows and six columns still need a cross edge; the result must be a bijection between the six active sites on each side. Check all legal bijections against the physical off-diagonal pair budgets <=2-e (the eligible condition). The deterministic recursion labels 337 survivors indexed 0..336; CH[2] itself is #146. The old marking ranks 34,35,36 count 2,56,279; higher rank impossible from the three actual closed-star relations. Independently, the first real kernel 27I−9H+J has a negative direction on 221 glues, none is rejected only by the 44I+11H−2J cone. Remaining 116: old rank 34: 1 nonsquare (#165); old rank 35: 16 square and 3 nonsquare; old rank 36: 52 square and 44 nonsquare. Every accepted real block has rank 36. Remaining arithmetic only, no Fano or symmetries assumed.

## Lifting the singular **old** markings correctly
The desired full marking space W has dimension 38 over F7 and square discriminant. Drop one old E_i site from each closed star C_i, i=0,1,2: (4I+A)e_i is a true global relation and each omitted old site occurs in exactly its own relation, with coefficient 1. The other 36 old marks thus span all old marks. Let r be their Gram rank and take a nondegenerate r-row principal pivot block. All s=36−r remaining old residuals Z live in its nondegenerate complement of dimension 2+s and are mutually orthogonal of norm zero. Take diagonal form (1,...,1,d), with d=1 or3 according to the square class of the old pivot determinant. Every orbit of the **labelled** old Z list is represented:
* s=0: empty.
* s=1: 0 or a fixed nonzero isotropic u.
* s=2: (0,0); (u,au) for a∈F7 plus (0,u); and an independent orthogonal pair iff the 4-space is split. An independent pair does not exist on the actual #165 nonsquare old pivot. The classification follows Witt extension, fixing linear dependencies, not merely norms.

For each physical new E3/E4 row x supported by v, the unknown residual p in that form satisfies its self norm and the exact linear pairings to Z. Compute these old residual pairings by subtracting the result of the pivot solution from (4−v) on the list of s old nonpivots. Enumerate all 7^(2+s) coordinates (max 2401). For each realization of the residuals already chosen, a point p inside their span is fixed; points outside with the same norm and all the same pairings to this span are in one stabilizer orbit (Witt). For a quota with demand >1, exclusions in earlier branches must exclude an entire orbit, not just an arbitrarily chosen point; this preserves subsequent stabilizers. Choices with the same v but p=0 and p≠0 isotropic are not interchangeable if one lies in a fixed old span.

## Geometry of the sixteen labels
For E3 use the completed adjacent pivot j=C2; for E4 use C0. For x in E_h, the pair x,j has exactly two common neighbors, one of them h. Consequently x chooses precisely one site of N_H(j) excluding h. Only the eight old ports s with K[h,s]=1 in this set can occur; every such quota is ≤1 because s and h already share j. All 8 ports are occupied once. In particular each of the sixteen sought vertices has a fixed physical label (h,s), without specifying its contact word, residual, or matching. This makes compatibility propagation between two yet unchosen labels safe. More generally, if an unsatisfied exact quota requires r members of a domain D, any prospective vertex outside D must be compatible with ≥r members of D, and a member needs ≥r−1 other members. The source alternates this small-domain pruning with a branch on a minimum remaining quota.

## Controls
ctl 146 0 n 18076 Z [] [(166408, (0, 0), [], 36), (131624, (1, 2), [], 37)]
ctl 3 0 n 24389 Z [] [(524840, (0, 0), [], 36), (524840, (1, 3), [], 36), (680, (1, 0), [], 37)]
ctl 0 0 n 33306 Z [[0, 0, 0]] [(199176, (0, 0, 1), [0], 36)]
ctl 0 1 n 34027 Z [[1, 2, 3]] [(680, (1, 5, 4), [2], 37)]
ctl 165 00 n 21511 Z [[0, 0, 0, 0], [0, 0, 0, 0]] [(37750856, (0, 0, 2, 2), [0, 0], 35)]
ctl 165 10 n 22393 Z [[0, 0, 1, 3], [0, 0, 0, 0]] [(591368, (0, 0, 3, 0), [3, 0], 36)]
ctl 165 11 n 19600 Z [[0, 0, 1, 3], [0, 0, 1, 3]] [(680, (0, 0, 4, 1), [6, 6], 36)]
ctl 165 12 n 20335 Z [[0, 0, 1, 3], [0, 0, 2, 6]] [(100872, (0, 0, 5, 5), [1, 2], 36)]
ctl 165 13 n 21217 Z [[0, 0, 1, 3], [0, 0, 3, 2]] [(2164232, (0, 0, 0, 5), [3, 2], 36)]
ctl 165 14 n 20580 Z [[0, 0, 1, 3], [0, 0, 4, 5]] [(2165256, (0, 0, 0, 2), [4, 2], 36)]
ctl 165 15 n 20825 Z [[0, 0, 1, 3], [0, 0, 5, 1]] [(808, (0, 0, 5, 2), [2, 3], 36)]
ctl 165 16 n 20384 Z [[0, 0, 1, 3], [0, 0, 6, 4]] [(33320, (0, 0, 0, 4), [1, 6], 36)]
ctl 165 01 n 22148 Z [[0, 0, 0, 0], [0, 0, 1, 3]] [(131624, (0, 0, 6, 2), [0, 3], 36)]

Every single site listed passes the physical single-row constraints, exact real principal tests, and its stated finite-field norm and cross equations. The last integer is the **direct** mod-7 rank on the expanded physical 40-vertex matrix, not an assumed dimension. In particular #3 has the same physical row with zero and with nonzero isotropic residual, and each of the 9 #165 frames has a genuine individually admissible row. No surviving site in a local control is a full graph.

## Exact run and reproduction
The 221 real-infeasible glues were removed before any finite-field extension. Every one of the remaining 116 glues exhausted every admissible labelled old frame with no sixteen-station extension (96 single-frame glues, 19 two-frame glues, one nine-frame glue, in total 143 frame runs). All counts reported as exhausted have zero cutoff and zero solution; a halted search is never a certificate. The integer decisions were completed across equivalent variants that use different optional necessary filters. The attached unified verifier runs without a node or time cap. Its node counts may differ from individual run receipts. No layout among the 337 is identified with any other.

For an independent replay with Python 3.10+, NumPy and SciPy, run `OPENBLAS_NUM_THREADS=1 python3 2026-12-20-rank38-pentagon-entire-glue.py`. Two optional integer arguments are a half-open range of glue indices, e.g. `...py 160 166`; disjoint ranges can be run in parallel. The 39-point sparse input is `CH[2]`, embedded in the source. The per-glue receipt contains the old rank and a list of (old-frame tag, number of search nodes). For a complete run the verifier asserts the real-cone and finite-rank totals stated above, 116 surviving inputs, 143 complete frames. The optional controls script and text give exact single-site positive examples in split, nonsplit and old-degenerate sectors. It does not claim that any of those sites can participate in a complete sixteen-station extension.

In addition to the explicit constraints above, the unified implementation may discard a partial set when its true old/new pair common-neighbor budget is overspent, and when either full partial real Gram ceases to be PSD by fraction-free exact symmetric elimination. Its cheap pair interval screen rounds only outwards before squaring. These are necessary tests; success of any individual one is not a completion. No arithmetical condition assumes rank 36 for the putative *full* graph.
